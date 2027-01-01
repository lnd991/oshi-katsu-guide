# -*- coding: utf-8 -*-
"""推し活手帳 _posts/*.md から縦型ショート動画を一括生成する。

使い方:
  python make_short_videos.py --limit 2      # お試し
  python make_short_videos.py --all          # 30本生成

必要なもの: ffmpeg / ffprobe、edge-tts、numpy、scipy
"""
import argparse
import csv
import glob
import json
import os
import re
import subprocess
import wave

import numpy as np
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


# ---------------------------------------------------------------- build one video
def build_video(no, post, redo=False):
    theme = THEMES[(no - 1) % len(THEMES)]
    tcolor = theme["bg"] if theme["name"] == "night" else theme["ink"]
    bgm_idx = ((no - 1) * 5 + 2) % len(BGM_VARIANTS)
    voice, rate, pitch = VOICES[(no - 1) % len(VOICES)]
    slug = re.sub(r"^\d{4}-\d{2}-\d{2}-", "", os.path.splitext(os.path.basename(post["path"]))[0])
    base = f"{no:02d}-{slug}"
    vdir = os.path.join(WORK, base)
    os.makedirs(vdir, exist_ok=True)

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
    contents = contents[:max_sections]

    scenes = []
    # scene 0: title
    scenes.append({"kind": "title", "title": post["title"], "desc": truncate(post["desc"], 40)})
    for sec in contents:
        scenes.append({"kind": "section", "header": sec["title"], "items": sec["items"]})
    scenes.append({"kind": "end"})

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
        if sc["kind"] == "title":
            title_lines = wrap_title(sc["title"])
            y = 430
            for k, line in enumerate(title_lines):
                filters.append(drawtext(line, "(w-text_w)/2", y + k * 62, 44, tcolor,
                                        FONT_B, st + k * 0.15, en, fade=(k > 0),
                                        box=theme["accents"][0], border=16))
            y2 = 430 + len(title_lines) * 62 + 26
            sub_lines = wrap_chars(sc["desc"], 18)[:2]
            for k, line in enumerate(sub_lines):
                filters.append(drawtext(line, "(w-text_w)/2", y2 + k * 36, 24, theme["soft"],
                                        FONT_M, st + 0.4 + k * 0.15, en, fade=True))
        elif sc["kind"] == "section":
            accent = theme["accents"][(si) % len(theme["accents"])]
            htxt = theme["bg"] if theme["name"] == "night" else theme["ink"]
            filters.append(drawtext(truncate(sc["header"], 15), "60", 150, 34, htxt, FONT_B, st, en,
                                    fade=True, box=accent, border=14))
            for k, item in enumerate(sc["items"]):
                y = 300 + k * 120
                ts = st + 0.6 + k * 0.9
                filters.append(drawtext("●", "60", y + 9, 18, theme["bullet"], FONT_M, ts, en, fade=True))
                for li, line in enumerate(wrap_chars(item, 19)[:2]):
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
        return row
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

    return {"no": no, "video": base + ".mp4", "title": post["title"],
            "theme": theme["name"], "bgm": bgm_idx, "voice": voice,
            "rate": rate, "pitch": pitch, "seconds": round(total_dur, 1)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--redo-from", type=int, default=0,
                    help="この番号以上の動画を強制的に作り直す")
    args = ap.parse_args()

    os.makedirs(WORK, exist_ok=True)
    os.makedirs(OUT, exist_ok=True)

    # BGM 6種を事前生成（60秒）
    for vi in range(len(BGM_VARIANTS)):
        p = os.path.join(WORK, f"bgm_{vi}.wav")
        if not os.path.exists(p):
            make_bgm(vi, 60.0, p)
            print("bgm", vi, "done", flush=True)

    posts = [parse_post(p) for p in sorted(glob.glob(os.path.join(POSTS, "*.md")))]
    posts = [p for p in posts if p]
    if args.limit:
        posts = posts[:args.limit]

    existing = {}
    for p in glob.glob(os.path.join(OUT, "*.mp4")):
        nn, _, slug = os.path.splitext(os.path.basename(p))[0].partition("-")
        if nn.isdigit():
            existing[slug] = int(nn)
    next_no = max(existing.values(), default=0) + 1

    rows = []
    for post in posts:
        slug = re.sub(r"^\d{4}-\d{2}-\d{2}-", "", os.path.splitext(os.path.basename(post["path"]))[0])
        no = existing.get(slug)
        if no is None:
            no = next_no
            next_no += 1
        print(f"[{no:02d}] {post['title']}", flush=True)
        row = build_video(no, post, redo=(args.redo_from and no >= args.redo_from))
        rows.append(row)
        print("   ->", row["video"], row["theme"], "bgm", row["bgm"], row["voice"],
              row["seconds"], "s", flush=True)

    with open(os.path.join(OUT, "manifest.csv"), "w", newline="", encoding="utf-8-sig") as f:
        wr = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        wr.writeheader()
        wr.writerows(rows)
    print("ALL DONE", len(rows), flush=True)


if __name__ == "__main__":
    main()
