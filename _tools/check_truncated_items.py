# -*- coding: utf-8 -*-
"""動画内テキストが wrap_chars(item,19)[:2] の上限38文字を超えて
途切れる（39文字目以降が描画されない）項目を調査する。"""
import glob
import importlib.util
import os
import re
import sys

ROOT = r"C:\Users\chi\Downloads\oshi-katsu-guide"
SCRIPT = os.path.join(ROOT, "_tools", "make_short_videos.py")

spec = importlib.util.spec_from_file_location("msv", SCRIPT)
msv = importlib.util.module_from_spec(spec)
spec.loader.exec_module(msv)

CAP = 19 * 2  # 1行19文字 x 最大2行 = 38文字


def build_items(post):
    """make_short_videos.build_video と同じロジックで項目を作る"""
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
    return contents


def main():
    paths = sorted(glob.glob(os.path.join(ROOT, "_posts", "*.md")))
    bad_videos = []
    total_items = 0
    bad_items = 0
    worst = []
    for p in paths:
        post = msv.parse_post(p)
        items = [i for sec in build_items(post) for i in sec["items"]]
        total_items += len(items)
        over = [i for i in items if len(i) > CAP]
        if over:
            bad_videos.append(os.path.basename(p))
            bad_items += len(over)
            for i in over:
                worst.append((len(i), os.path.basename(p), i[:45]))
    print(f"記事数: {len(paths)}")
    print(f"動画内項目の総数: {total_items}")
    print(f"38文字超（途切れる）項目数: {bad_items}（{len(bad_videos)} 記事）")
    print()
    worst.sort(reverse=True)
    print("--- 切れ幅が大きい順 先頭20件 ---")
    for n, f, t in worst[:20]:
        print(f"{n:3d}文字  {f}\n       {t}…")


if __name__ == "__main__":
    sys.exit(main())
