# -*- coding: utf-8 -*-
"""YouTube の説明文に「動画内で38文字で途切れた項目の全文」を追記して一括更新する。

- 認証: ~/.config/oshi-katsu-youtube/（batch_upload_youtube.py と同一 OAuth）
- チャンネル確認: 推し活手帳 (UC3YP1oS_ab3CuvGdO7x6Vlg) を verify してから更新
- 入力: videos/metadata.json (yt_description), videos/youtube_upload_results.json (video_id)
- 対象: count_affected_videos.build_contents と同じ描画ロジックで38文字超の項目がある動画
- 逐次保存: videos/youtube_description_updates.json（再実行時は更新済みをスキップ）
- 使い方: python _tools\\update_youtube_descriptions.py --dry   （表示のみ）
          python _tools\\update_youtube_descriptions.py          （実更新）
"""
import glob
import importlib.util
import json
import os
import re
import sys

ROOT = r"C:\Users\chi\Downloads\oshi-katsu-guide"
CHANNEL_ID = "UC3YP1oS_ab3CuvGdO7x6Vlg"
CAP = 19 * 2  # 38文字
MARK = "▼動画内で表示しきれなかった本文（全文）"

os.environ.setdefault(
    "YOUTUBE_CLIENT_SECRETS",
    os.path.expanduser(r"~\.config\oshi-katsu-youtube\client_secrets.json"))
sys.path.insert(0, r"C:\Users\chi\Downloads\blog-videos\youtube-upload")

# count_affected_videos.py から描画ロジックを取り込む
spec = importlib.util.spec_from_file_location(
    "cav", os.path.join(ROOT, "_tools", "count_affected_videos.py"))
cav = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cav)

import upload_to_youtube as up  # noqa: E402


def clean(t):
    """markdown の残骸を軽く除去して1行に畳む"""
    t = re.sub(r"^#+\s*", "", t, flags=re.M)
    t = re.sub(r"\|[\s:\-|]+\|", " ", t)   # テーブル区切り行
    t = t.replace("|", "／")
    t = re.sub(r"\s+", " ", t).strip()
    return t


def collect_targets():
    """{(video, video_id): [途切れた項目 全文]} を返す"""
    meta = {m["video"]: m for m in json.load(
        open(os.path.join(ROOT, "videos", "metadata.json"), encoding="utf-8")) if m.get("video")}
    results = {r["video"]: r for r in json.load(
        open(os.path.join(ROOT, "videos", "youtube_upload_results.json"), encoding="utf-8"))}
    targets = {}
    for p in sorted(glob.glob(os.path.join(ROOT, "_posts", "*.md"))):
        slug = re.sub(r"^\d{4}-\d{2}-\d{2}-", "", os.path.splitext(os.path.basename(p))[0])
        post = cav.msv.parse_post(p)
        over = [i for s in cav.build_contents(post) for i in s["items"] if len(i) > CAP]
        if not over:
            continue
        video = meta.get(next((v for v, m in meta.items()
                               if m.get("slug") == slug), ""), None)
        video = video and video.get("video")
        if not video:
            continue
        rid = results.get(video)
        if not rid or not rid.get("video_id"):
            continue
        targets[(video, rid["video_id"])] = over
    return targets, meta


def build_description(base, over):
    if MARK in base:
        return base, None
    block = "\n\n" + MARK + "\n" + "\n".join("・" + clean(i) for i in over)
    marker = "\n\n推し活手帳｜"
    if marker in base:
        new = base.replace(marker, block + marker, 1)
    else:
        new = base + block
    if len(new) > 4900:
        new = new[:4890] + "…"
    return new, block


def main():
    dry = "--dry" in sys.argv
    targets, meta = collect_targets()
    done_path = os.path.join(ROOT, "videos", "youtube_description_updates.json")
    done = {}
    if os.path.exists(done_path):
        done = {r["video"]: r for r in json.load(open(done_path, encoding="utf-8"))}
    print(f"対象動画: {len(targets)}  (更新済みスキップ: {sum(1 for (v, _) in targets if v in done)})",
          flush=True)

    # metadata.json に全文を保存（記録用・再現用）
    changed_meta = False
    for (video, _vid), over in targets.items():
        if video in meta and "yt_description_full" not in meta[video]:
            new, _ = build_description(meta[video].get("yt_description", ""), over)
            meta[video]["yt_description_full"] = new
            changed_meta = True
    if changed_meta:
        with open(os.path.join(ROOT, "videos", "metadata.json"), "w", encoding="utf-8") as f:
            json.dump(list(meta.values()), f, ensure_ascii=False, indent=1)
        print("metadata.json に yt_description_full を保存", flush=True)

    if dry:
        for (video, vid), over in sorted(targets.items()):
            if video in done:
                continue
            base = meta[video].get("yt_description", "")
            new, _ = build_description(base, over)
            print(f"\n=== {video} -> {vid}  {len(base)} -> {len(new)} 字")
            print(clean(over[0])[:60] + "…")
        return

    yt = up.get_authenticated_service(up.find_client_secrets())
    print("channel ok:", up.verify_channel(yt, CHANNEL_ID), flush=True)

    from googleapiclient import errors
    for (video, vid), over in sorted(targets.items()):
        if video in done and done[video].get("ok"):
            continue
        base = meta[video].get("yt_description", "")
        new, _ = build_description(base, over)
        try:
            sn = yt.videos().list(part="snippet", id=vid).execute()["items"][0]["snippet"]
            sn["description"] = new
            yt.videos().update(part="snippet", body={"id": vid, "snippet": sn}).execute()
            row = {"video": video, "video_id": vid, "ok": True,
                   "before": len(base), "after": len(new), "items": len(over)}
            print(f"UPDATED {video} ({len(base)} -> {len(new)} 字)", flush=True)
        except errors.HttpError as e:
            row = {"video": video, "video_id": vid, "ok": False,
                   "error": (e.content or b"").decode("utf-8", "replace")[:200]}
            print(f"FAILED {video}: {row['error']}", flush=True)
        done[video] = row
        with open(done_path, "w", encoding="utf-8") as f:
            json.dump(list(done.values()), f, ensure_ascii=False, indent=1)

    ok = sum(1 for r in done.values() if r.get("ok"))
    print(f"\n完了: 成功 {ok} / 記録 {len(done)}", flush=True)


if __name__ == "__main__":
    main()
