# -*- coding: utf-8 -*-
"""_posts/*.md から動画用サムネイル（1080x1920 PNG）を生成する。

背景テーマ(6) x レイアウト(6) を組み合わせ、30枚すべて見た目が変わるようにする。
使い方: python make_thumbnails.py
出力: C:\\Users\\chi\\Downloads\\blog-videos\\oshi-shorts\\thumbs\\
"""
import glob
import os
import re
import subprocess

import make_short_videos as m

W, H = 1080, 1920
OUT = r"C:\Users\chi\Downloads\oshi-katsu-guide\videos\thumbs"
WORK = r"C:\Users\chi\Downloads\oshi-katsu-guide\cache\oshi_thumbs"
CATS = {"live": "ライブ", "goods": "グッズ", "ticket": "チケット",
        "record": "記録", "budget": "予算"}


def t(text, x, y, fs, color, font=m.FONT_M, box=None, border=24):
    return m.drawtext(text, x, y, fs, color, font, box=box, border=border)


def title_lines(s, n, max_lines):
    all_lines = m.wrap_chars(s, n)
    lines = all_lines[:max_lines]
    if len(all_lines) > max_lines:
        lines[-1] = lines[-1][:-1] + "…"
    return lines


def base(theme, grid=True, margin=True):
    f = []
    if grid:
        f.append(f"drawgrid=w={W}:h={int(theme['grid'] * 1.5)}:t=2:c={theme['line']}@0.55")
    if margin:
        f.append(f"drawbox=x=78:y=0:w=3:h={H}:color={theme['margin']}@0.6:t=fill")
    return f


def layout_0(theme, tc, post, idx, cat):
    a = theme["accents"]
    f = base(theme)
    title = title_lines(post["title"], 11, 2)
    for k, line in enumerate(title):
        f.append(t(line, "(w-text_w)/2", 760 + k * 116, 82, tc, m.FONT_B, box=a[0], border=26))
    f.append(t(cat, "(w-text_w)/2", 1040, 40, tc, m.FONT_B, box=a[1], border=18))
    f.append(t("● ● ●", "(w-text_w)/2", 1180, 46, a[2]))
    return f


def layout_1(theme, tc, post, idx, cat):
    a = theme["accents"]
    f = base(theme, grid=False)
    f.append(f"drawbox=x=880:y=0:w=120:h=520:color={a[0]}@0.85:t=fill")
    title = title_lines(post["title"], 12, 3)
    for k, line in enumerate(title):
        f.append(t(line, "90", 300 + k * 104, 76, theme["ink"], m.FONT_B))
    f.append(t(cat, "92", 800, 38, tc, m.FONT_B, box=a[1], border=16))
    f.append(t(f"No.{idx + 1:02d}", "w-text_w-90", 1250, 230, a[0], m.FONT_B))
    return f


def layout_2(theme, tc, post, idx, cat):
    a = theme["accents"]
    f = base(theme)
    f.append(f"drawbox=x=0:y=0:w={W}:h=560:color={a[0]}@0.9:t=fill")
    title = title_lines(post["title"], 11, 3)
    for k, line in enumerate(title):
        f.append(t(line, "80", 160 + k * 108, 84, tc, m.FONT_B))
    items = post["sections"][0]["items"][:3] if post["sections"] else []
    for k, item in enumerate(items):
        y = 780 + k * 110
        f.append(t("●", "90", y + 14, 26, theme["bullet"], m.FONT_M))
        f.append(t(m.truncate(item, 18), "140", y, 44, theme["ink"], m.FONT_M))
    f.append(t(f"No.{idx + 1:02d}", "w-text_w-90", 1500, 120, theme["soft"], m.FONT_B))
    return f


def layout_3(theme, tc, post, idx, cat):
    a = theme["accents"]
    f = base(theme)
    f.append(f"drawbox=x=0:y=0:w=130:h={H}:color={a[0]}@0.9:t=fill")
    title = title_lines(post["title"], 10, 3)
    for k, line in enumerate(title):
        f.append(t(line, "200", 320 + k * 104, 78, theme["ink"], m.FONT_B))
    f.append(t(cat, "202", 1010, 38, tc, m.FONT_B, box=a[1], border=16))
    f.append(f"drawbox=x=200:y=1320:w=560:h=44:color={a[2]}@0.9:t=fill")
    f.append(t(f"No.{idx + 1:02d}", "200", 1480, 96, theme["soft"], m.FONT_B))
    return f


def layout_4(theme, tc, post, idx, cat):
    a = theme["accents"]
    f = base(theme, grid=False)
    f.append(t("推し活", "(w-text_w)/2", 360, 190, theme["soft"]))
    f.append(f"drawbox=x=0:y=1180:w={W}:h=560:color={a[1]}@0.9:t=fill")
    f.append(t(cat, "80", 1070, 36, tc, m.FONT_B, box=a[0], border=16))
    title = title_lines(post["title"], 12, 2)
    for k, line in enumerate(title):
        f.append(t(line, "80", 1280 + k * 108, 78, tc, m.FONT_B))
    return f


def layout_5(theme, tc, post, idx, cat):
    a = theme["accents"]
    f = base(theme)
    title = title_lines(post["title"], 12, 2)
    for k, line in enumerate(title):
        f.append(t(line, "(w-text_w)/2", 520 + k * 104, 78, theme["ink"], m.FONT_B))
    f.append(f"drawbox=x=140:y=860:w=640:h=90:color={a[0]}@0.9:t=fill")
    f.append(f"drawbox=x=240:y=940:w=500:h=80:color={a[1]}@0.9:t=fill")
    f.append(f"drawbox=x=180:y=1010:w=560:h=70:color={a[2]}@0.9:t=fill")
    f.append(t(cat, "(w-text_w)/2", 1130, 40, tc, m.FONT_B, box=a[3], border=18))
    f.append(t(f"No.{idx + 1:02d}", "(w-text_w)/2", 1300, 120, theme["soft"], m.FONT_B))
    return f


LAYOUTS = [layout_0, layout_1, layout_2, layout_3, layout_4, layout_5]


def main():
    os.makedirs(OUT, exist_ok=True)
    os.makedirs(WORK, exist_ok=True)
    posts = [m.parse_post(p) for p in sorted(glob.glob(os.path.join(m.POSTS, "*.md")))]
    posts = [p for p in posts if p]
    by_slug = {re.sub(r"^\d{4}-\d{2}-\d{2}-", "", os.path.splitext(os.path.basename(p["path"]))[0]): p
               for p in posts}
    videos = sorted(glob.glob(os.path.join(m.OUT, "*.mp4")))
    for vpath in videos:
        stem = os.path.splitext(os.path.basename(vpath))[0]
        nn, _, slug = stem.partition("-")
        post = by_slug.get(slug)
        if not post or not nn.isdigit():
            print("skip (no matching post):", stem, flush=True)
            continue
        idx = int(nn) - 1
        theme = m.THEMES[idx % len(m.THEMES)]
        tc = theme["bg"] if theme["name"] == "night" else theme["ink"]
        cat = CATS.get(post["category"], post["category"])
        variant = (idx * 7 + 3) % len(LAYOUTS)
        name = stem
        filters = LAYOUTS[variant](theme, tc, post, idx, cat)
        filters.append(t(m.SITE, "(w-text_w)/2", 1760, 30, theme["soft"], m.FONT_M))
        filters.append(t(f"No.{idx + 1:02d}", "900", 1830, 26, theme["soft"], m.FONT_M))
        fpath = os.path.join(WORK, name + ".txt")
        with open(fpath, "w", encoding="utf-8") as fh:
            fh.write("[0:v]" + ",\n".join(filters) + "[v]")
        out = os.path.join(OUT, name + ".png")
        subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
                        "-f", "lavfi", "-i", f"color=c={theme['bg']}:s={W}x{H}:d=1",
                        "-/filter_complex", fpath, "-map", "[v]", "-frames:v", "1",
                        "-update", "1", out], check=True)
        print(f"[{idx + 1}] {name} theme={theme['name']} layout={variant}", flush=True)
    print("THUMBS DONE", flush=True)


if __name__ == "__main__":
    main()
