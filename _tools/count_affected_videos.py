# -*- coding: utf-8 -*-
"""動画ごとに、描画項目が38文字（19字×2行）を超えて途切れる動画を数える。
make_short_videos.build_video と同じ scenes 構築ロジックを再現する。"""
import csv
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

CAP = 19 * 2  # 38文字


def build_contents(post):
    """build_video と同じ（270〜290行）"""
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

    est_chars = len(post["title"]) + 8
    for sec in contents[:3]:
        est_chars += len(sec["title"]) + sum(min(len(i), 30) + 2 for i in sec["items"][:3])
    max_sections = 3 if est_chars <= 150 else 2
    return contents[:max_sections]


def main():
    # slug -> 動画ファイル名（videos/metadata.json）
    import json
    with open(os.path.join(ROOT, "videos", "metadata.json"), encoding="utf-8") as f:
        meta = json.load(f)
    slug2video = {m.get("slug", ""): m.get("video", "") for m in meta if m.get("slug")}

    paths = sorted(glob.glob(os.path.join(ROOT, "_posts", "*.md")))
    affected = []      # (video, max_len, 代表テキスト)
    clean = []
    no_video = []
    for p in paths:
        base = os.path.splitext(os.path.basename(p))[0]
        slug = re.sub(r"^\d{4}-\d{2}-\d{2}-", "", base)
        post = msv.parse_post(p)
        items = [i for sec in build_contents(post) for i in sec["items"]]
        over = [i for i in items if len(i) > CAP]
        video = slug2video.get(slug, "")
        if not video:
            no_video.append(slug)
        if over:
            worst = max(over, key=len)
            affected.append((video or f"(動画未対応: {slug})", len(worst), worst[:40]))
        else:
            clean.append(video or slug)

    print(f"記事（=動画）総数: {len(paths)}")
    print(f"38文字超の項目を持つ動画: {len(affected)}")
    print(f"途切れなしの動画: {len(clean)}")
    if no_video:
        print(f"manifestに対応がない記事: {len(no_video)} -> {no_video[:5]}")
    print()
    affected.sort(key=lambda x: -x[1])
    print("--- 切れ幅が大きい順 全件（先頭40）---")
    for v, n, t in affected[:40]:
        print(f"{n:3d}文字  {v}\n       {t}…")

    # 台帳（youtube_upload_results.json）に載っているか
    yr = os.path.join(ROOT, "videos", "youtube_upload_results.json")
    if os.path.exists(yr):
        import json
        with open(yr, encoding="utf-8") as f:
            up = json.load(f)
        up_videos = {r.get("video", "") for r in up}
        hit = [v for v, _, _ in affected if v in up_videos]
        print()
        print(f"YouTubeにアップ済みかつ対象の動画: {len(hit)}")


if __name__ == "__main__":
    sys.exit(main())
