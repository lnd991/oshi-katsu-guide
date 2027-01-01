# -*- coding: utf-8 -*-
"""推し活手帳 _posts/*.md から縦型ショート動画を一括生成する。

使い方:
  python make_short_videos.py --limit 2      # お試し
  python make_short_videos.py --all          # 30本生成
  python make_short_videos.py --audit        # 既存動画の文字途切れを全件検査（生成しない）

生成後チェック:
  各動画の生成時に、(1)実際に drawtext で描画する文字列と記事の原文を突き合わせて
  「画面に出ない文字（途切れ）」がないか検査し、(2)生成したMP4からフレームを
  抽出してWindows標準OCR（_tools/windows_ocr.ps1、日本語）で描画文字を検証する。
  結果は videos/text_fit_report.json に蓄積し、NG の本があれば一覧を出して
  終了コード1。生成前にも、これから作る記事だけを同じ基準（1）で検査し、
  問題があれば描画を止める（続行は --allow-overflow、OCR無効化は --no-ocr）。

必要なもの: ffmpeg / ffprobe、edge-tts、numpy、scipy
"""
import argparse
import csv
import difflib
import glob
import json
import os
import re
import subprocess
import sys
import unicodedata
import wave

import numpy as np
from PIL import Image
from scipy.signal import lfilter

ROOT = r"C:\Users\chi\Downloads\oshi-katsu-guide"
POSTS = os.path.join(ROOT, "_posts")
WORK = r"C:\Users\chi\Downloads\oshi-katsu-guide\cache\oshi_batch"
OUT = r"C:\Users\chi\Downloads\oshi-katsu-guide\videos"
EDGE = r"C:\Users\chi\.local\bin\edge-tts.exe"

FONT_B = r"C\:/Windows/Fonts/YuGothB.ttc"
FONT_M = r"C\:/Windows/Fonts/YuGothM.ttc"

SR = 44100
W, H = 720, 1280
FPS = 30

SITE = "推し活手帳"
TAGLINE = "初心者のための推し活ガイド"

# ---------------------------------------------------------------- themes
THEMES = [
    dict(name="techo", bg="#fdf6e9", line="#e8dcc4", margin="#f2b8c6", ink="#4a3f33",
         soft="#7a6c58", grid=64, accents=["#f2b8c6", "#bfe3d0", "#d8cdf0", "#f5e3a8"], bullet="#d95d67"),
    dict(name="night", bg="#1c2340", line="#2c3559", margin="#f2b8c6", ink="#fdf6e9",
         soft="#b9c3e8", grid=80, accents=["#ff8fb3", "#7de2c0", "#b8a8ff", "#ffe08a"], bullet="#ff8fb3"),
    dict(name="mint", bg="#eef7f1", line="#d5ead9", margin="#a8d8bc", ink="#33453a",
         soft="#6b7f70", grid=56, accents=["#f2b8c6", "#bfe3d0", "#d8cdf0", "#f5e3a8"], bullet="#d95d67"),
    dict(name="lavender", bg="#f3effa", line="#e2dbf0", margin="#c9b8e8", ink="#3b3448",
         soft="#6f6683", grid=72, accents=["#d8cdf0", "#f2b8c6", "#bfe3d0", "#f5e3a8"], bullet="#b0567a"),
    dict(name="paper", bg="#f5f1e8", line="#ddd6c6", margin="#8a8378", ink="#2f2c26",
         soft="#5f5a50", grid=48, accents=["#d9cbb0", "#c8b8a0", "#e0d5c0", "#cfc4ad"], bullet="#8a5a44"),
    dict(name="sakura", bg="#fdf1f4", line="#f5dde3", margin="#e8a8b8", ink="#4a3339",
         soft="#7d6268", grid=60, accents=["#f2b8c6", "#f5e3a8", "#d8cdf0", "#bfe3d0"], bullet="#d95d67"),
]

# ---------------------------------------------------------------- voices
VOICES = [
    ("ja-JP-NanamiNeural", "+10%", "+20Hz"),
    ("ja-JP-NanamiNeural", "+14%", "+40Hz"),
    ("ja-JP-KeitaNeural", "+8%", "+0Hz"),
    ("ja-JP-NanamiNeural", "+5%", "+0Hz"),
    ("ja-JP-NanamiNeural", "+12%", "+30Hz"),
    ("ja-JP-NanamiNeural", "+18%", "+50Hz"),
]

# ---------------------------------------------------------------- bgm
BGM_VARIANTS = [
    dict(order=[0, 1, 2, 3, 0, 1, 3, 0], step=0.50, oct=0, decay=6.0, echo=0.28, pad=0.030,
         pattern=[0, 2, 3, 1, 4, 2, 5, 1]),
    dict(order=[3, 0, 2, 1, 3, 0, 1, 0], step=0.45, oct=12, decay=7.0, echo=0.20, pad=0.024,
         pattern=[3, 4, 5, 4, 2, 3, 4, 5]),
    dict(order=[2, 3, 0, 1, 2, 3, 1, 0], step=0.55, oct=0, decay=5.0, echo=0.34, pad=0.036,
         pattern=[0, 1, 2, 3, 4, 3, 2, 1]),
    dict(order=[0, 2, 3, 1, 0, 2, 1, 3], step=0.375, oct=12, decay=8.0, echo=0.16, pad=0.022,
         pattern=[5, 3, 4, 2, 3, 1, 2, 0]),
    dict(order=[0, 3, 1, 0, 2, 3, 1, 2], step=0.40, oct=12, decay=9.0, echo=0.30, pad=0.018,
         pattern=[0, 2, 4, 5, 4, 2, 3, 1]),
    dict(order=[0, 1, 2, 3, 0, 1, 2, 3], step=0.60, oct=0, decay=4.5, echo=0.25, pad=0.040,
         pattern=[0, 1, 2, 3, 4, 5]),
]

CHORDS = [
    (60, [60, 64, 67]),  # C
    (55, [55, 59, 62]),  # G
    (57, [57, 60, 64]),  # Am
    (53, [53, 57, 60]),  # F
]


def midi_freq(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def make_bgm(variant_idx, seconds, path):
    p = BGM_VARIANTS[variant_idx]
    N = int(SR * seconds)
    mix = np.zeros(N)

    def add(sig, start):
        i0 = int(start * SR)
        n = min(len(sig), N - i0)
        if n > 0:
            mix[i0:i0 + n] += sig[:n]

    def pluck(midi, start, amp=1.0, decay=6.0, length=1.8):
        f = midi_freq(midi)
        n = int(length * SR)
        dt = np.arange(n) / SR
        env = np.exp(-dt * decay) * (1 - np.exp(-dt * 80))
        w = (np.sin(2 * np.pi * f * dt)
             + 0.45 * np.sin(2 * np.pi * 2 * f * dt) * np.exp(-dt * 4)
             + 0.15 * np.sin(2 * np.pi * 3 * f * dt) * np.exp(-dt * 6))
        add(amp * env * w, start)

    bar = 4.0
    nbars = int(seconds // bar) + 1
    patt = p["pattern"]
    for b in range(nbars):
        start = b * bar
        if start >= seconds:
            break
        ci = p["order"][b % len(p["order"])]
        root, triad = CHORDS[ci]
        tones = [triad[0] + p["oct"], triad[1] + p["oct"], triad[2] + p["oct"],
                 triad[0] + 12 + p["oct"], triad[1] + 12 + p["oct"], triad[2] + 12 + p["oct"]]
        # pad
        n = int(bar * SR)
        dt = np.arange(n) / SR
        env = np.clip(dt / 0.7, 0, 1) * np.clip((bar - dt) / 0.9, 0, 1)
        pad = np.zeros(n)
        for m in triad:
            f = midi_freq(m)
            pad += (np.sin(2 * np.pi * f * dt)
                    + 0.5 * np.sin(2 * np.pi * f * 1.003 * dt)
                    + 0.5 * np.sin(2 * np.pi * f * 0.997 * dt))
        add(p["pad"] * env * pad, start)
        # bass
        for bb in (0.0, 2.0):
            pluck(root - 12, start + bb, amp=0.30, decay=2.2, length=2.0)
        # arpeggio
        nsteps = int(bar / p["step"])
        for s in range(nsteps):
            note = tones[patt[s % len(patt)] % len(tones)]
            vel = 0.9 if s % 2 == 0 else 0.55
            pluck(note, start + s * p["step"], amp=0.26 * vel, decay=p["decay"], length=1.5)

    def delay(x, sec):
        d = int(sec * SR)
        y = np.zeros_like(x)
        y[d:] = x[:-d]
        return y

    mix = mix + p["echo"] * delay(mix, 0.5) + (p["echo"] * 0.4) * delay(mix, 1.0)
    a = 0.35
    mix = lfilter([a], [1, -(1 - a)], mix)
    fi = int(1.5 * SR)
    mix[:fi] *= np.linspace(0, 1, fi)
    fo = int(3.0 * SR)
    mix[-fo:] *= np.linspace(1, 0, fo)
    mix = mix / np.max(np.abs(mix)) * 0.7
    left = mix
    right = np.concatenate([np.zeros(12), mix[:-12]]) * 0.97
    stereo = np.stack([left, right], axis=1)
    pcm = (np.clip(stereo, -1, 1) * 32767).astype(np.int16)
    with wave.open(path, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())


# ---------------------------------------------------------------- parsing
def clean_md(s):
    s = re.sub(r"<[^>]+>", "", s)          # html tags
    s = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", s)  # links
    s = s.replace("`", "").replace("**", "").replace("__", "")
    return s.strip()


def parse_post(path):
    txt = open(path, encoding="utf-8").read()
    m = re.match(r"---\s*\n(.*?)\n---\s*\n(.*)", txt, re.S)
    if not m:
        return None
    fm, body = m.group(1), m.group(2)
    meta = {}
    for line in fm.splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip().strip('"')
    sections = []
    cur = None
    intro = []
    for raw in body.splitlines():
        line = raw.strip()
        if line.startswith("## "):
            cur = {"title": clean_md(line[3:]), "items": [], "paras": []}
            sections.append(cur)
        elif line.startswith("# "):
            continue
        elif line.startswith("- ") and cur is not None:
            it = clean_md(line[2:])
            if it:
                cur["items"].append(it)
        elif line and cur is not None:
            cur["paras"].append(clean_md(line))
        elif line and cur is None and not line.startswith("出典"):
            intro.append(clean_md(line))
    sections = [s for s in sections if s["items"] or s["paras"]]
    return {"path": path, "title": meta.get("title", ""), "desc": meta.get("description", ""),
            "category": meta.get("category", ""), "date": meta.get("date", ""),
            "intro": intro, "sections": sections}


# ---------------------------------------------------------------- text
def sanitize(s):
    s = (s.replace("\\", "／").replace("'", "’").replace("%", "％")
         .replace("[", "［").replace("]", "］").replace("(", "（").replace(")", "）")
         .replace(":", "：").replace(",", "、").replace(";", "；"))
    return s


def wrap_chars(s, n):
    return [s[i:i + n] for i in range(0, len(s), n)] or [""]


def wrap_title(s, n=13):
    if len(s) <= n:
        return [s]
    if len(s) <= n * 2:
        mid = (len(s) + 1) // 2
        for off in range(0, 5):
            for cand in (mid - off, mid + off):
                if 0 < cand < len(s) and s[cand - 1] in "の・、。はをにでと":
                    return [s[:cand], s[cand:]]
        return [s[:mid], s[mid:]]
    return [s[:n], s[n:n * 2 - 1] + "…"]


def truncate(s, n):
    return s if len(s) <= n else s[: n - 1] + "…"


def q(s):
    return "'" + sanitize(s) + "'"


def drawtext(text, x, y, fs, color, font=FONT_M, start=None, end=None,
             fade=False, box=None, border=14):
    parts = [f"drawtext=fontfile='{font}'", f"text={q(text)}", f"fontcolor={color}",
             f"fontsize={fs}", f"x={x}", f"y={y}"]
    if box:
        parts += ["box=1", f"boxcolor={box}@0.9", f"boxborderw={border}"]
    if start is not None:
        parts.append(f"enable='between(t,{start:.2f},{end:.2f})'")
        if fade:
            parts.append(f"alpha='clip((t-{start:.2f})/0.35,0,1)'")
    return ":".join(parts)


def scenes_of(post):
    """動画に載せるシーン列を作る（生成と検査の共用ロジック）。"""
    contents = build_contents(post)
    scenes = [{"kind": "title", "title": post["title"],
               "desc": truncate(post["desc"], 40), "desc_full": post["desc"]}]
    for sec in contents:
        scenes.append({"kind": "section", "header": sec["title"], "items": sec["items"]})
    scenes.append({"kind": "end"})
    return scenes


def plan_scene_texts(scenes):
    """各シーンの drawtext に渡す文字列を決める。描画と検査の単一の出典。"""
    plan = []
    for sc in scenes:
        if sc["kind"] == "title":
            plan.append({"kind": "title",
                         "title_lines": wrap_title(sc["title"]),
                         "sub_lines": wrap_chars(sc["desc"], 18)[:2],
                         "title_full": sc["title"], "desc_full": sc["desc_full"]})
        elif sc["kind"] == "section":
            plan.append({"kind": "section",
                         "header_shown": truncate(sc["header"], 15),
                         "header_full": sc["header"],
                         "item_lines": [wrap_chars(it, 19)[:2] for it in sc["items"]],
                         "item_full": list(sc["items"])})
        else:
            plan.append({"kind": "end"})
    return plan


def audit_plan(plan):
    """描画する文字と原文を突き合わせ、画面に出ない（途切れる）文字を検出する。

    戻り値: 問題の文字列リスト。空なら全ての文字が画面に出る。
    """
    issues = []
    for e in plan:
        if e["kind"] == "title":
            lines = e["title_lines"]
            shown = sum(len(l) for l in lines) - sum(1 for l in lines if l.endswith("…"))
            if shown < len(e["title_full"]):
                issues.append(f"タイトル: {len(e['title_full'])}文字中 {shown}文字のみ表示"
                              f"（{e['title_full']}）")
            d = sum(len(l) for l in e["sub_lines"])
            if d < len(e["desc_full"]):
                issues.append(f"説明: {len(e['desc_full'])}文字中 {d}文字のみ表示"
                              f"（{e['desc_full']}）")
        elif e["kind"] == "section":
            hs = e["header_shown"]
            hshown = len(hs) - (1 if hs.endswith("…") else 0)
            if hshown < len(e["header_full"]):
                issues.append(f"見出し: {len(e['header_full'])}文字中 {hshown}文字+「…」で省略"
                              f"（{e['header_full']}）")
            for full, lines in zip(e["item_full"], e["item_lines"]):
                s = sum(len(l) for l in lines)
                if s < len(full):
                    issues.append(f"本文: {len(full)}文字中 {s}文字のみ表示"
                                  f"（{len(full) - s}文字が失われる）「{full}」")
    return issues


def audit_post(post):
    """記事の動画について、描画される文字の欠落を検査する。"""
    return audit_plan(plan_scene_texts(scenes_of(post)))


def record_audit(base, issues, ocr_issues=None):
    """生成後の検査結果を videos/text_fit_report.json に蓄積する。"""
    import datetime
    path = os.path.join(OUT, "text_fit_report.json")
    data = {}
    if os.path.exists(path):
        try:
            data = json.load(open(path, encoding="utf-8"))
        except Exception:
            data = {}
    ocr_issues = ocr_issues or []
    data[base] = {"checked_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                  "result": "ng" if (issues or ocr_issues) else "ok",
                  "issues": issues,
                  "ocr_issues": ocr_issues}
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    return path


# ---------------------------------------------------------------- OCR audit
OCR_PS1 = os.path.join(os.path.dirname(os.path.abspath(__file__)), "windows_ocr.ps1")
_ocr_warned = False


def _norm_ocr(s):
    s = unicodedata.normalize("NFKC", s or "")
    return re.sub(r"\s+", "", s)


def _ocr_run(crop_paths):
    """Windows標準OCRヘルパーで複数画像を一括OCRする。{絶対パス: 読み取り文字列}"""
    inp = "\n".join(crop_paths)
    r = subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass",
                        "-File", OCR_PS1],
                       input=inp, capture_output=True, text=True,
                       encoding="utf-8", timeout=600)
    if r.returncode != 0:
        raise RuntimeError((r.stderr or "")[-500:])
    start = r.stdout.find("[")
    items = json.loads(r.stdout[start:]) if start >= 0 else []
    return {it["path"]: it.get("text", "") for it in items}


def ocr_audit_video(mp4_path, plan, starts, scenes, vdir, enabled=True):
    """生成したMP4の各シーンからフレームを抽出し、Windows OCRで描画文字を検証する。

    戻り値: (状態, 問題リスト)。状態は "ok" / "ng" / "skip"（OCR利用不可・無効時）。
    """
    global _ocr_warned
    if not enabled:
        return "skip", []
    try:
        from PIL import Image as _Image  # noqa: F401  (PIL必須の早期チェック)
        odir = os.path.join(vdir, "ocr")
        os.makedirs(odir, exist_ok=True)
        tasks = []  # (label, expected, frame_path, box)
        for si, (sc, p) in enumerate(zip(scenes, plan)):
            t = starts[si] + min(max(sc["dur"] - 1.5, 1.2), 3.2)
            frame_path = os.path.join(odir, f"f{si}.png")
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{t:.2f}",
                            "-i", mp4_path, "-frames:v", "1", frame_path],
                           check=True, capture_output=True)
            if p["kind"] == "title":
                for k, line in enumerate(p["title_lines"]):
                    y = 430 + k * 62
                    tasks.append((f"シーン{si + 1} タイトル{k + 1}行目", line,
                                  frame_path, (0, y - 8, W, y + 58), 2))
                y2 = 430 + len(p["title_lines"]) * 62 + 26
                for k, line in enumerate(p["sub_lines"]):
                    y = y2 + k * 36
                    tasks.append((f"シーン{si + 1} 説明{k + 1}行目", line,
                                  frame_path, (0, y - 4, W, y + 32), 4))
            elif p["kind"] == "section":
                tasks.append((f"シーン{si + 1} 見出し", p["header_shown"],
                              frame_path, (36, 144, 700, 214), 2))
                for k, lines in enumerate(p["item_lines"]):
                    for li, line in enumerate(lines):
                        y = 300 + k * 120 + li * 36
                        tasks.append((f"シーン{si + 1} 本文{k + 1}-{li + 1}行目", line,
                                      frame_path, (88, y - 4, 712, y + 34), 3))
            else:
                tasks.append((f"シーン{si + 1} エンドカード名", SITE,
                              frame_path, (0, 512, W, 586), 2))
                tasks.append((f"シーン{si + 1} タグライン", TAGLINE,
                              frame_path, (0, 636, W, 676), 3))

        # 切り抜き画像を作って一括OCR
        crop_paths, meta = [], []
        frames = {}
        for idx, (label, expected, frame_path, box, scale) in enumerate(tasks):
            if frame_path not in frames:
                frames[frame_path] = Image.open(frame_path).convert("RGB")
            x0, y0, x1, y1 = box
            x0, y0 = max(0, x0), max(0, y0)
            x1, y1 = min(W, x1), min(H, y1)
            cp = os.path.join(odir, f"c{idx}.png")
            crop = frames[frame_path].crop((x0, y0, x1, y1))
            if scale > 1:
                crop = crop.resize((crop.width * scale, crop.height * scale),
                                   Image.LANCZOS)
            crop.save(cp)
            crop_paths.append(cp)
            meta.append((label, expected, cp))
        texts = _ocr_run(crop_paths)

        issues = []
        for label, expected, cp in meta:
            exp = expected[:-1] if expected.endswith("…") else expected
            ne, no = _norm_ocr(exp), _norm_ocr(texts.get(cp, ""))
            ratio = difflib.SequenceMatcher(None, ne, no).ratio() if ne else 1.0
            if ratio >= 0.55 or (expected.endswith("…") and ne and ne in no):
                continue
            issues.append(f"OCR[{label}] 想定「{expected}」 OCR「{no[:60]}」 類似度{ratio:.2f}")
        return ("ng" if issues else "ok"), issues
    except Exception as e:
        if not _ocr_warned:
            print(f"   ocr-check skip（Windows OCRを利用できません: {e}）", flush=True)
            _ocr_warned = True
        return "skip", []


def build_contents(post):
    """記事から動画シーンの本文（セクション×項目）を作る。生成と検査の共用ロジック。"""
    contents = []
    for sec in post["sections"]:
        items = sec["items"][:3]
        if not items and sec.get("paras"):
            text = "".join(sec["paras"])
            sents = [x.strip() for x in re.split(r"(?<=。)", text) if x.strip()]
            items = ["".join(sents[i:i + 2]) for i in range(0, len(sents), 2)][:3]
        if items:
            contents.append({"title": sec["title"], "items": items})
    if not contents and post["intro"]:
        text = "".join(post["intro"])
        sents = [x.strip() for x in re.split(r"(?<=。)", text) if x.strip()]
        items = ["".join(sents[i:i + 2]) for i in range(0, len(sents), 2)][:3]
        contents.append({"title": post["title"], "items": items})

    # 尺が長くなりすぎないように、推定文字数からセクション数を調整
    est_chars = len(post["title"]) + 8
    for sec in contents[:3]:
        est_chars += len(sec["title"]) + sum(min(len(i), 30) + 2 for i in sec["items"][:3])
    max_sections = 3 if est_chars <= 150 else 2
    return contents[:max_sections]


# ---------------------------------------------------------------- build one video
def build_video(no, post, redo=False, ocr=True):
    theme = THEMES[(no - 1) % len(THEMES)]
    tcolor = theme["bg"] if theme["name"] == "night" else theme["ink"]
    bgm_idx = ((no - 1) * 5 + 2) % len(BGM_VARIANTS)
    voice, rate, pitch = VOICES[(no - 1) % len(VOICES)]
    slug = re.sub(r"^\d{4}-\d{2}-\d{2}-", "", os.path.splitext(os.path.basename(post["path"]))[0])
    base = f"{no:02d}-{slug}"
    vdir = os.path.join(WORK, base)
    os.makedirs(vdir, exist_ok=True)

    scenes = scenes_of(post)
    plan = plan_scene_texts(scenes)

    # narration per scene
    for si, sc in enumerate(scenes):
        if sc["kind"] == "title":
            text = sc["title"] + "。"
        elif sc["kind"] == "section":
            joined = "".join(it if it.endswith(("。", "！", "？")) else it + "、"
                             for it in sc["items"]).rstrip("、")
            text = sc["header"] + "。" + joined + "。"
        else:
            text = f"{SITE}でした。"
        txt_path = os.path.join(vdir, f"n{si}.txt")
        mp3_path = os.path.join(vdir, f"n{si}.mp3")
        with open(txt_path, "w", encoding="utf-8") as f:
            f.write(text)
        if not (os.path.exists(mp3_path) and os.path.getsize(mp3_path) > 1000):
            subprocess.run([EDGE, "-f", txt_path, "-v", voice, "--rate", rate,
                            "--pitch", pitch, "--write-media", mp3_path, "--no-progress"],
                           check=True, capture_output=True)
        dur = float(subprocess.check_output(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration",
             "-of", "default=noprint_wrappers=1:nokey=1", mp3_path]).decode().strip())
        sc["nar"] = dur
        if sc["kind"] == "title":
            sc["dur"] = max(4.0, dur + 1.2)
        elif sc["kind"] == "section":
            sc["dur"] = max(4.8, dur + 1.4)
        else:
            sc["dur"] = max(3.4, dur + 1.0)

    starts = []
    t0 = 0.0
    for sc in scenes:
        starts.append(t0)
        t0 += sc["dur"]
    total_dur = t0

    # ---- video filter
    filters = [f"[0:v]drawgrid=w={W}:h={theme['grid']}:t=1:c={theme['line']}@0.55",
               f"drawbox=x=52:y=0:w=2:h={H}:color={theme['margin']}@0.6:t=fill"]

    for si, sc in enumerate(scenes):
        st, en = starts[si], starts[si] + sc["dur"]
        p = plan[si]
        if sc["kind"] == "title":
            title_lines = p["title_lines"]
            y = 430
            for k, line in enumerate(title_lines):
                filters.append(drawtext(line, "(w-text_w)/2", y + k * 62, 44, tcolor,
                                        FONT_B, st + k * 0.15, en, fade=(k > 0),
                                        box=theme["accents"][0], border=16))
            y2 = 430 + len(title_lines) * 62 + 26
            sub_lines = p["sub_lines"]
            for k, line in enumerate(sub_lines):
                filters.append(drawtext(line, "(w-text_w)/2", y2 + k * 36, 24, theme["soft"],
                                        FONT_M, st + 0.4 + k * 0.15, en, fade=True))
        elif sc["kind"] == "section":
            accent = theme["accents"][(si) % len(theme["accents"])]
            htxt = theme["bg"] if theme["name"] == "night" else theme["ink"]
            filters.append(drawtext(p["header_shown"], "60", 150, 34, htxt, FONT_B, st, en,
                                    fade=True, box=accent, border=14))
            for k, (item, item_lines) in enumerate(zip(p["item_full"], p["item_lines"])):
                y = 300 + k * 120
                ts = st + 0.6 + k * 0.9
                filters.append(drawtext("●", "60", y + 9, 18, theme["bullet"], FONT_M, ts, en, fade=True))
                for li, line in enumerate(item_lines):
                    filters.append(drawtext(line, "96", y + li * 36, 28, theme["ink"],
                                            FONT_M, ts + li * 0.1, en, fade=True))
        else:
            filters.append(drawtext(SITE, "(w-text_w)/2", 520, 54, tcolor, FONT_B,
                                    st + 0.2, en, fade=True, box=theme["accents"][1], border=18))
            filters.append(drawtext(TAGLINE, "(w-text_w)/2", 640, 26, theme["soft"], FONT_M,
                                    st + 0.6, en, fade=True))

    filters.append(drawtext(SITE, "(w-text_w)/2", 1150, 22, theme["soft"], FONT_M))
    filters.append(f"fade=t=out:st={total_dur - 0.8:.2f}:d=0.8:color={theme['bg']}[v]")
    filter_path = os.path.join(vdir, "filter.txt")

    # ---- audio filter
    bgm_path = os.path.join(WORK, f"bgm_{bgm_idx}.wav")
    n = len(scenes)
    a = []
    for si in range(n):
        ms = int((starts[si] + 0.3) * 1000)
        a.append(f"[{si + 1}:a]aresample=48000,adelay={ms}:all=1[a{si}]")
    a.append(f"[{n + 1}:a]aresample=48000,volume=0.20,afade=t=in:st=0:d=1.5,"
             f"afade=t=out:st={total_dur - 2.5:.2f}:d=2.5[mus]")
    a.append("".join(f"[a{si}]" for si in range(n)) +
             f"amix=inputs={n}:normalize=0:duration=longest[nar]")
    a.append("[nar][mus]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.95,apad[aout]")
    filter_txt = ",\n".join(filters) + ";\n" + ";\n".join(a)
    with open(filter_path, "w", encoding="utf-8") as f:
        f.write(filter_txt)

    out_path = os.path.join(OUT, base + ".mp4")
    row = {"no": no, "video": base + ".mp4", "title": post["title"],
           "theme": theme["name"], "bgm": bgm_idx, "voice": voice,
           "rate": rate, "pitch": pitch, "seconds": round(total_dur, 1)}

    if not redo and os.path.exists(out_path) and os.path.getsize(out_path) > 100000:
        print("   skip (already exists)", flush=True)
    else:
        common = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
                  "-f", "lavfi", "-i", f"color=c={theme['bg']}:s={W}x{H}:d={total_dur:.2f}:r={FPS}"]
        for si in range(n):
            common += ["-i", os.path.join(vdir, f"n{si}.mp3")]
        common += ["-i", bgm_path,
                   "-/filter_complex", filter_path,
                   "-map", "[v]", "-map", "[aout]", "-t", f"{total_dur:.2f}"]
        encoders = [
            ["-c:v", "h264_nvenc", "-preset", "p5", "-rc", "vbr", "-cq", "22", "-b:v", "0",
             "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", out_path],
            ["-c:v", "libx264", "-preset", "fast", "-crf", "20",
             "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", out_path],
        ]
        for ei, enc in enumerate(encoders):
            try:
                subprocess.run(common + enc, check=True)
                break
            except subprocess.CalledProcessError:
                if ei == len(encoders) - 1:
                    raise
                print("   nvenc failed, falling back to libx264", flush=True)

    # ---- 生成後の検査（1）描画文字列と原文の突き合わせ / （2）生成MP4のOCR検証
    issues = audit_plan(plan)
    ocr_state, ocr_issues = ("skip", [])
    if os.path.exists(out_path):
        ocr_state, ocr_issues = ocr_audit_video(out_path, plan, starts, scenes, vdir,
                                                enabled=ocr)
    record_audit(base, issues, ocr_issues)
    row["text_fit"] = "ng" if issues else "ok"
    row["ocr_fit"] = ocr_state
    if issues:
        print(f"   text-check NG（途切れ {len(issues)} 件）:", flush=True)
        for msg in issues:
            print(f"     - {msg}", flush=True)
    else:
        print("   text-check OK", flush=True)
    if ocr_state == "ng":
        print(f"   ocr-check NG（不一致 {len(ocr_issues)} 件）:", flush=True)
        for msg in ocr_issues:
            print(f"     - {msg}", flush=True)
    elif ocr_state == "ok":
        print("   ocr-check OK", flush=True)
    else:
        print("   ocr-check skip", flush=True)
    return row


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--redo-from", type=int, default=0,
                    help="この番号以上の動画を強制的に作り直す")
    ap.add_argument("--audit", action="store_true",
                    help="生成後チェック: 既存動画の描画テキストを全件検査して終了")
    ap.add_argument("--allow-overflow", action="store_true",
                    help="途切れ記事があっても生成を止めない")
    ap.add_argument("--no-ocr", action="store_true",
                    help="生成後のWindows OCR検証を無効化する")
    args = ap.parse_args()

    os.makedirs(WORK, exist_ok=True)
    os.makedirs(OUT, exist_ok=True)

    posts = [parse_post(p) for p in sorted(glob.glob(os.path.join(POSTS, "*.md")))]
    posts = [p for p in posts if p]
    if args.limit:
        posts = posts[:args.limit]

    def slug_of(post):
        return re.sub(r"^\d{4}-\d{2}-\d{2}-", "",
                      os.path.splitext(os.path.basename(post["path"]))[0])

    existing = {}
    for p in glob.glob(os.path.join(OUT, "*.mp4")):
        nn, _, slug = os.path.splitext(os.path.basename(p))[0].partition("-")
        if nn.isdigit():
            existing[slug] = int(nn)
    next_no = max(existing.values(), default=0) + 1

    # ---- テキスト検査（文字途切れの検出）
    #   --audit : 全記事を報告して終了（生成はしない）
    #   生成時  : これから実際に描画される記事だけを対象にし、問題があれば中止
    #            （生成後は build_video 内でもう一度検査してレポートに残す）
    if args.audit:
        targets = posts
    else:
        targets = [p for p in posts
                   if slug_of(p) not in existing
                   or (args.redo_from and existing[slug_of(p)] >= args.redo_from)]

    report = []
    for post in targets:
        issues = audit_post(post)
        if issues:
            report.append((slug_of(post), post["title"], issues))

    if args.audit or report:
        total = sum(len(x[2]) for x in report)
        if args.audit:
            # 既存動画の描画テキストを全件検査（動画は作らない）
            for post in posts:
                slug = slug_of(post)
                no = existing.get(slug, 0)
                base = f"{no:02d}-{slug}" if no else slug
                record_audit(base, audit_post(post))
            print(f"text-check（全件・生成後検査）: {len(posts)} 記事 / "
                  f"問題 {len(report)} 記事・{total} 件", flush=True)
        else:
            print(f"text-check（生成前）: 生成対象 {len(targets)} 記事 / "
                  f"問題 {len(report)} 記事・{total} 件", flush=True)
        for slug, title, issues in report:
            print(f"\n[{slug}] {title}", flush=True)
            for msg in issues:
                print(f"  - {msg}", flush=True)
        if args.audit:
            print(f"\n結果を {os.path.join(OUT, 'text_fit_report.json')} に保存しました。",
                  flush=True)
            return 0 if not report else 1
        if report and not args.allow_overflow:
            print("\n途切れがあるため生成を中止しました。"
                  "（記事を短くするか、続行するなら --allow-overflow）", flush=True)
            return 1
        if report:
            print("\n--allow-overflow を指定したので生成を続行します。", flush=True)

    # BGM 6種を事前生成（60秒）
    for vi in range(len(BGM_VARIANTS)):
        p = os.path.join(WORK, f"bgm_{vi}.wav")
        if not os.path.exists(p):
            make_bgm(vi, 60.0, p)
            print("bgm", vi, "done", flush=True)

    rows = []
    for post in posts:
        slug = re.sub(r"^\d{4}-\d{2}-\d{2}-", "", os.path.splitext(os.path.basename(post["path"]))[0])
        no = existing.get(slug)
        if no is None:
            no = next_no
            next_no += 1
        print(f"[{no:02d}] {post['title']}", flush=True)
        row = build_video(no, post, redo=(args.redo_from and no >= args.redo_from),
                          ocr=not args.no_ocr)
        rows.append(row)
        print("   ->", row["video"], row["theme"], "bgm", row["bgm"], row["voice"],
              row["seconds"], "s", flush=True)

    with open(os.path.join(OUT, "manifest.csv"), "w", newline="", encoding="utf-8-sig") as f:
        wr = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        wr.writeheader()
        wr.writerows(rows)
    print("ALL DONE", len(rows), flush=True)

    # ---- 生成後チェックの集計
    ng = [r for r in rows if r.get("text_fit") == "ng"]
    ocr_ng = [r for r in rows if r.get("ocr_fit") == "ng"]
    ocr_skip = [r for r in rows if r.get("ocr_fit") == "skip"]
    if ng:
        print(f"\ntext-check: {len(ng)}/{len(rows)} 本に文字の途切れがあります:", flush=True)
        for r in ng:
            print(f"  - {r['video']}", flush=True)
    if ocr_ng:
        print(f"\nocr-check: {len(ocr_ng)}/{len(rows)} 本にOCR不一致があります:", flush=True)
        for r in ocr_ng:
            print(f"  - {r['video']}", flush=True)
    if ocr_skip:
        print(f"\nocr-check: {len(ocr_skip)} 本はOCRを実行できませんでした（Windows OCR利用不可）", flush=True)
    if ng or ocr_ng:
        print(f"詳細: {os.path.join(OUT, 'text_fit_report.json')}", flush=True)
        return 1
    print(f"text-check: 全 {len(rows)} 本 OK（途切れなし）", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
