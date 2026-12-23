# -*- coding: utf-8 -*-
"""推し活手帳チャンネルへ30本のショートを一括アップロードする。

- 認証: ~/.config/oshi-katsu-youtube/ (推し活手帳チャンネル用の OAuth トークン)
- 結果: yoshi-shorts/youtube_upload_results.json に逐次保存（再実行時は済んだ分をスキップ）
- クォータ超過 (403 quotaExceeded) を検知したら停止する
"""
import json
import os
import sys

os.environ["YOUTUBE_CLIENT_SECRETS"] = os.path.expanduser(r"~\.config\oshi-katsu-youtube\client_secrets.json")
sys.path.insert(0, r"C:\Users\chi\Downloads\blog-videos\youtube-upload")

import upload_to_youtube as up
from googleapiclient import errors
from googleapiclient.http import MediaFileUpload

CHANNEL_ID = "UC3YP1oS_ab3CuvGdO7x6Vlg"
BASE = r"C:\Users\chi\Downloads\oshi-katsu-guide\videos"
META = os.path.join(BASE, "metadata.json")
RESULTS = os.path.join(BASE, "youtube_upload_results.json")
CATEGORY = "22"  # People & Blogs


def load_results():
    if os.path.exists(RESULTS):
        with open(RESULTS, encoding="utf-8") as f:
            return {r["video"]: r for r in json.load(f)}
    return {}


def save_results(done):
    with open(RESULTS, "w", encoding="utf-8") as f:
        json.dump(list(done.values()), f, ensure_ascii=False, indent=1)


def main():
    max_new = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    with open(META, encoding="utf-8") as f:
        rows = json.load(f)
    done = load_results()

    youtube = up.get_authenticated_service(up.find_client_secrets())
    channel = up.verify_channel(youtube, CHANNEL_ID)
    print("channel ok:", channel, flush=True)

    uploaded_now = 0
    for row in rows:
        if row["video"] in done:
            print("skip", row["video"], flush=True)
            continue
        if max_new and uploaded_now >= max_new:
            print("MAX NEW REACHED - stopping", flush=True)
            break
        body = {
            "snippet": {
                "title": row["yt_title"],
                "description": row["yt_description"],
                "tags": [t for t in row["yt_tags"] if t],
                "categoryId": CATEGORY,
            },
            "status": {"privacyStatus": "public", "selfDeclaredMadeForKids": False},
        }
        video_path = os.path.join(BASE, row["video"])
        try:
            insert_request = youtube.videos().insert(
                part="snippet,status", body=body,
                media_body=MediaFileUpload(video_path, chunksize=-1, resumable=True))
            video_id = up.resumable_upload(insert_request)
        except errors.HttpError as err:
            content = (err.content or b"").decode("utf-8", "replace")
            if "uploadLimitExceeded" in content or "exceeded the number of videos" in content:
                print("UPLOAD LIMIT EXCEEDED - stopping (resets later)", flush=True)
                break
            if err.resp.status == 403 and ("quota" in content.lower() or "exceeded" in content.lower()):
                print("QUOTA EXCEEDED - stopping", flush=True)
                break
            print("UPLOAD FAILED", row["video"], err.resp.status, content[:300], flush=True)
            continue
        thumb = row.get("thumbnail")
        if thumb and os.path.exists(thumb):
            try:
                youtube.thumbnails().set(
                    videoId=video_id,
                    media_body=MediaFileUpload(thumb)).execute()
                print("thumbnail set", flush=True)
            except errors.HttpError as err:
                print("thumbnail failed", (err.content or b"")[:200], flush=True)
        done[row["video"]] = {"video": row["video"], "video_id": video_id,
                              "url": "https://youtu.be/" + video_id, "title": row["yt_title"]}
        uploaded_now += 1
        save_results(done)
        print("UPLOADED", row["video"], video_id, flush=True)

    save_results(done)
    print("TOTAL UPLOADED", len(done), flush=True)


if __name__ == "__main__":
    main()
