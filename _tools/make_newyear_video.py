# -*- coding: utf-8 -*-
"""2027年 元旦の挨拶ショート動画（121-happy-new-year-2027）を1本だけ生成する。

- デザイン: 和紙クリーム地に金二重枠・赤い初日の出・深紅帯（通常動画の罫線テーマとは変える）
- 内容: 明けましておめでとうございます / 昨年の感謝 / 新年の願い / 本年もよろしく
- CTA: 動画内には入れない（元旦の挨拶として自然に、かつ単一ファイルで全媒体に使えるように）。
  プラットフォーム別のCTAはキャプション側で付ける（YouTube=チャンネル登録、TikTok/IG=フォロー）。
- サムネイル: 1080x1920 PNG を thumbs/ に同時生成する。
"""
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_short_videos as m
from PIL import Image, ImageDraw, ImageFont

ROOT = m.ROOT
OUT = m.OUT
WORK = os.path.join(ROOT, "cache", "newyear2027")
os.makedirs(WORK, exist_ok=True)
os.makedirs(os.path.join(OUT, "thumbs"), exist_ok=True)

BASE = "121-happy-new-year-2027"
W, H = 720, 1280
CREAM = "#FFF7EA"
RED = "#B91C1C"
GOLD = "#C9A227"
GREEN = "#2E5E3A"
INK = "#33241A"
SOFT = "#7A6C58"

FONT_MIN = r"C\:/Windows/Fonts/yumin.ttf"
FONT_MINB = r"C\:/Windows/Fonts/yumindb.ttf"
P_MINB = r"C:\Windows\Fonts\yumindb.ttf"
P_GOTHB = r"C:\Windows\Fonts\YuGothB.ttc"
P_GOTHM = r"C:\Windows\Fonts\YuGothM.ttc"

VOICE = ("ja-JP-NanamiNeural", "+5%", "+0Hz")  # 落ち着いた挨拶向け


def make_bg(path):
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    # 金の二重枠
    d.rectangle([28, 28, W - 29, H - 29], outline=GOLD, width=4)
    d.rectangle([46, 46, W - 47, H - 47], outline=GOLD, width=2)
    # 初日の出（赤丸＋金の縁）
    cx, cy, r = W // 2, 150, 62
    d.ellipse([cx - r - 7, cy - r - 7, cx + r + 7, cy + r + 7], outline=GOLD, width=5)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED)
    # 小さな菱形オーナメント（緑・金・赤）
    for dx, col in ((-44, GREEN), (0, GOLD), (44, RED)):
        x, y, s = cx + dx, 252, 11
        d.polygon([(x, y - s), (x + s, y), (x, y + s), (x - s, y)], fill=col)
    # 下部の深紅帯（サイト名テキストはffmpegで載せる）
    d.rounded_rectangle([70, 1108, W - 70, 1212], radius=18, fill=RED)
    img.save(path)
    return path


def fit_font(text, path, size, max_w):
    f = ImageFont.truetype(path, size)
    tmp = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    while tmp.textlength(text, font=f) > max_w and size > 10:
        size -= 2
        f = ImageFont.truetype(path, size)
    return f


def centered(d, text, y, font, fill):
    w = d.textlength(text, font=font)
    d.text(((W - w) / 2, y), text, font=font, fill=fill)
    return y + font.size


def make_thumb(path):
    tw, th = 1080, 1920
    img = Image.new("RGB", (tw, th), CREAM)
    d = ImageDraw.Draw(img)
    d.rectangle([42, 42, tw - 43, th - 43], outline=GOLD, width=6)
    d.rectangle([69, 69, tw - 70, th - 70], outline=GOLD, width=3)
    cx, cy, r = tw // 2, 330, 120
    d.ellipse([cx - r - 12, cy - r - 12, cx + r + 12, cy + r + 12], outline=GOLD, width=8)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED)
    for dx, col in ((-66, GREEN), (0, GOLD), (66, RED)):
        x, y, s = cx + dx, 540, 17
        d.polygon([(x, y - s), (x + s, y), (x, y + s), (x - s, y)], fill=col)

    def ctext(text, y, font, fill):
        w = d.textlength(text, font=font)
        d.text(((tw - w) / 2, y), text, font=font, fill=fill)
        return y + font.size

    y = ctext("2 0 2 7 年", 640, ImageFont.truetype(P_GOTHB, 72), RED)
    y += 56
    for line in ("あけまして", "おめでとうございます"):
        f = fit_font(line, P_MINB, 104, tw - 200)
        y = ctext(line, y, f, INK) + 28
    y += 30
    y = ctext("推し活手帳", y, ImageFont.truetype(P_GOTHB, 62), INK) + 18
    ctext("初心者のための推し活ガイド", y, ImageFont.truetype(P_GOTHM, 42), SOFT)
    d.rounded_rectangle([105, 1560, tw - 105, 1716], radius=28, fill=RED)
    f = fit_font("推し活手帳｜初心者のための推し活ガイド", P_GOTHB, 46, tw - 320)
    w = d.textlength("推し活手帳｜初心者のための推し活ガイド", font=f)
    d.text(((tw - w) / 2, 1612), "推し活手帳｜初心者のための推し活ガイド", font=f, fill="#FFFFFF")
    img.save(path)
    return path


SCENES = [
    {"nar": "明けましておめでとうございます。推し活手帳です。"},
    {"nar": "昨年は、推し活手帳をご覧いただきありがとうございました。"
            "チケットや現場、グッズの準備に少しでもお役に立てていれば嬉しいです。"},
    {"nar": "新しい一年、推しに会える機会が無理なく楽しく訪れますように。"
            "申込や準備、記録を、ひとつずつ一緒に整えていきましょう。"},
    {"nar": "本年もよろしくお願いいたします。"},
]


def main():
    bg = make_bg(os.path.join(WORK, "bg.png"))
    thumb = make_thumb(os.path.join(OUT, "thumbs", BASE + ".png"))
    print("thumb:", thumb, flush=True)

    voice, rate, pitch = VOICE
    starts, total = [], 0.0
    for i, sc in enumerate(SCENES):
        starts.append(total)
        tp = os.path.join(WORK, f"n{i}.txt")
        mp = os.path.join(WORK, f"n{i}.mp3")
        with open(tp, "w", encoding="utf-8") as f:
            f.write(sc["nar"])
        if not (os.path.exists(mp) and os.path.getsize(mp) > 1000):
            subprocess.run([m.EDGE, "-f", tp, "-v", voice, "--rate", rate,
                            "--pitch", pitch, "--write-media", mp, "--no-progress"],
                           check=True, capture_output=True)
        dur = float(subprocess.check_output(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration",
             "-of", "default=noprint_wrappers=1:nokey=1", mp]).decode().strip())
        sc["dur"] = dur + (1.6 if i in (0, 3) else 1.8)
        total += sc["dur"]
    print("total", round(total, 1), "starts", [round(s, 1) for s in starts], flush=True)

    bgm = os.path.join(m.WORK, "bgm_0.wav")
    os.makedirs(m.WORK, exist_ok=True)
    if not os.path.exists(bgm):
        m.make_bgm(0, 60.0, bgm)

    F = []

    def txt(text, x, y, fs, color, font, st, en, fade=True):
        F.append(m.drawtext(text, x, y, fs, color, font, st, en, fade=fade))

    s0, e0 = starts[0], starts[0] + SCENES[0]["dur"]
    txt("2 0 2 7 年", "(w-text_w)/2", 340, 34, RED, m.FONT_B, s0 + 0.2, e0)
    txt("明けまして", "(w-text_w)/2", 420, 58, INK, FONT_MINB, s0 + 0.4, e0)
    txt("おめでとうございます", "(w-text_w)/2", 510, 52, INK, FONT_MINB, s0 + 0.7, e0)
    txt("推し活手帳です", "(w-text_w)/2", 630, 30, SOFT, m.FONT_M, s0 + 1.1, e0)

    for si, header, items in (
        (1, "昨年もありがとうございました",
         ["推し活手帳をご覧いただき、ありがとうございました。",
          "チケットや現場、グッズの準備に少しでもお役に立てていれば嬉しいです。"]),
        (2, "新しい一年の推し活へ",
         ["推しに会える機会が、無理なく楽しく訪れますように。",
          "申込・準備・記録を、ひとつずつ一緒に整えていきましょう。"]),
    ):
        st, en = starts[si], starts[si] + SCENES[si]["dur"]
        F.append(f"drawbox=x=60:y=330:w=600:h=88:color={RED}@0.95:t=fill:"
                 f"enable='between(t,{st:.2f},{en:.2f})'")
        txt(header, "(w-text_w)/2", 356, 36, "#FFFFFF", m.FONT_B, st + 0.2, en, fade=False)
        for k, item in enumerate(items):
            y = 510 + k * 190
            ts = st + 0.7 + k * 1.0
            txt("●", "60", y + 8, 18, RED, m.FONT_M, ts, en)
            for li, line in enumerate(m.wrap_chars(item, 17)[:2]):
                txt(line, "96", y + li * 44, 30, INK, m.FONT_M, ts + li * 0.1, en)

    s3, e3 = starts[3], starts[3] + SCENES[3]["dur"]
    txt("本年も", "(w-text_w)/2", 420, 54, INK, FONT_MINB, s3 + 0.2, e3)
    txt("よろしくお願いいたします", "(w-text_w)/2", 505, 44, INK, FONT_MINB, s3 + 0.5, e3)
    txt("推し活手帳｜初心者のための推し活ガイド", "(w-text_w)/2", 640, 26, SOFT,
        m.FONT_M, s3 + 0.9, e3)

    txt("推し活手帳｜初心者のための推し活ガイド", "(w-text_w)/2", 1142, 26, "#FFFFFF", m.FONT_B, None, None, fade=False)
    F.append(f"fade=t=in:st=0:d=0.6:color={CREAM}")
    F.append(f"fade=t=out:st={total - 0.8:.2f}:d=0.8:color={CREAM}[v]")
    fpath = os.path.join(WORK, "filter.txt")
    with open(fpath, "w", encoding="utf-8") as f:
        f.write("[0:v]" + ",\n".join(F) + ";\n")

    a = []
    for i in range(4):
        a.append(f"[{i + 1}:a]aresample=48000,adelay={int((starts[i] + 0.3) * 1000)}:all=1[a{i}]")
    a.append(f"[5:a]aresample=48000,volume=0.18,afade=t=in:st=0:d=1.5,"
             f"afade=t=out:st={max(0, total - 2.5):.2f}:d=2.5[mus]")
    a.append("".join(f"[a{i}]" for i in range(4)) + "amix=inputs=4:normalize=0:duration=longest[nar]")
    a.append("[nar][mus]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.95,apad[aout]")
    with open(fpath, "a", encoding="utf-8") as f:
        f.write(";\n".join(a))

    out_path = os.path.join(OUT, BASE + ".mp4")
    common = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
              "-loop", "1", "-i", bg]
    for i in range(4):
        common += ["-i", os.path.join(WORK, f"n{i}.mp3")]
    common += ["-i", bgm, "-/filter_complex", fpath, "-map", "[v]", "-map", "[aout]",
               "-t", f"{total:.2f}"]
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
            print("nvenc failed, fallback libx264", flush=True)
    print("DONE", out_path, round(total, 1), "s", flush=True)


if __name__ == "__main__":
    main()
