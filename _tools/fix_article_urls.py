# -*- coding: utf-8 -*-
"""新規10本（122〜131）の記事URL誤り（2026/12/21 → 実ビルドの2026/12/31）を修正する。

- metadata.json の article_url / yt_description / yt_description_full / instagram_caption を修正
- YouTube のライブ説明文も API で同じ置換を適用（推し活手帳チャンネルをverify済み）
- 使い方: python _tools\\fix_article_urls.py --dry   （表示のみ）
          python _tools\\fix_article_urls.py          （metadata + YouTube 更新）
"""
import json
import os
import re
import sys

ROOT = r"C:\Users\chi\Downloads\oshi-katsu-guide"
CHANNEL_ID = "UC3YP1oS_ab3CuvGdO7x6Vlg"

os.environ.setdefault(
    "YOUTUBE_CLIENT_SECRETS",
    os.path.expanduser(r"~\.config\oshi-katsu-youtube\client_secrets.json"))
sys.path.insert(0, r"C:\Users\chi\Downloads\blog-videos\youtube-upload")

import upload_to_youtube as up  # noqa: E402


def real_urls():
    sm = open(os.path.join(ROOT, "_site", "sitemap.xml"), encoding="utf-8").read()
    out = {}
    for loc in re.findall(r"<loc>([^<]+)</loc>", sm):
        if loc.endswith(".html"):
            out[os.path.basename(loc)[:-5]] = loc
    return out


def main():
    dry = "--dry" in sys.argv
    real = real_urls()
    mp = os.path.join(ROOT, "videos", "metadata.json")
    meta = json.load(open(mp, encoding="utf-8"))
    results = {r["video"]: r for r in json.load(
        open(os.path.join(ROOT, "videos", "youtube_upload_results.json"), encoding="utf-8"))}

    fixes = []  # (video, video_id, old_url, new_url)
    for m in meta:
        slug = m.get("slug")
        if not slug or slug not in real:
            continue
        want = real[slug]
        # YouTube判定は置換前の yt_description から取得する
        mm = re.search(r"記事はこちら: (\S+)", m.get("yt_description", ""))
        old_url = mm.group(1) if mm else None
        rid = results.get(m.get("video", ""))
        # 誤URLの候補: sitemap と違えば該当フィールド全部を差し替え
        for field in ("article_url", "yt_description", "yt_description_full", "instagram_caption"):
            val = m.get(field)
            if not val:
                continue
            for found in re.findall(r"https://lnd991\.github\.io/oshi-katsu-guide/\S+?\.html", val):
                if found != want:
                    m[field] = m[field].replace(found, want)
                    print(f"[meta] {m['video']} {field}: {found} -> {want}")
        if old_url and old_url != want and rid and rid.get("video_id"):
            fixes.append((m["video"], rid["video_id"], old_url, want))

    if dry:
        print(f"\nYouTube修正対象: {len(fixes)}件")
        for v, vid, old, new in fixes:
            print(f"  {v} ({vid})\n    {old}\n -> {new}")
        return

    with open(mp, "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=1)
    print(f"metadata.json 保存済み（{len(meta)}件）")

    if not fixes:
        print("YouTube修正対象なし")
        return

    yt = up.get_authenticated_service(up.find_client_secrets())
    print("channel ok:", up.verify_channel(yt, CHANNEL_ID), flush=True)

    from googleapiclient import errors
    log = []
    for video, vid, old, new in fixes:
        try:
            sn = yt.videos().list(part="snippet", id=vid).execute()["items"][0]["snippet"]
            if old not in sn["description"]:
                print(f"SKIP {video}: 誤URLが既にない")
                log.append({"video": video, "video_id": vid, "ok": True, "note": "already fixed"})
                continue
            sn["description"] = sn["description"].replace(old, new)
            yt.videos().update(part="snippet", body={"id": vid, "snippet": sn}).execute()
            print(f"UPDATED {video}: URL差し替え", flush=True)
            log.append({"video": video, "video_id": vid, "ok": True, "old": old, "new": new})
        except errors.HttpError as e:
            print(f"FAILED {video}: {(e.content or b'')[:200]}", flush=True)
            log.append({"video": video, "video_id": vid, "ok": False})
        with open(os.path.join(ROOT, "videos", "youtube_url_fixes.json"), "w", encoding="utf-8") as f:
            json.dump(log, f, ensure_ascii=False, indent=1)
    ok = sum(1 for r in log if r.get("ok"))
    print(f"\n完了: 成功 {ok} / {len(log)}", flush=True)


if __name__ == "__main__":
    main()
