# -*- coding: utf-8 -*-
"""30本のショート動画に対応するYouTube/Instagram用メタデータを作る。

出力: C:\\Users\\chi\\Downloads\\blog-videos\\oshi-shorts\\metadata.json
"""
import glob
import json
import os
import re
import urllib.request

import make_short_videos as m

SITE_URL = "https://lnd991.github.io"
INDEX_URL = SITE_URL + "/oshi-katsu-guide/"
OUT = os.path.join(m.OUT, "metadata.json")
CAT_LABEL = {"live": "ライブ・持ち物", "goods": "グッズ", "ticket": "チケット・申込",
             "record": "参戦記録", "budget": "予算・安全"}


def article_urls():
    html = urllib.request.urlopen(INDEX_URL, timeout=30).read().decode("utf-8", "replace")
    mapping = {}
    for href in re.findall(r'href="(/oshi-katsu-guide/[^"#?]+\.html)"', html):
        slug = os.path.basename(href)[:-5]
        mapping[slug] = SITE_URL + href
    return mapping


def main():
    posts = [m.parse_post(p) for p in sorted(glob.glob(os.path.join(m.POSTS, "*.md")))]
    posts = [p for p in posts if p]
    by_slug = {re.sub(r"^\d{4}-\d{2}-\d{2}-", "", os.path.splitext(os.path.basename(p["path"]))[0]): p
               for p in posts}
    urls = article_urls()
    videos = sorted(glob.glob(os.path.join(m.OUT, "*.mp4")))
    rows = []
    for vpath in videos:
        stem = os.path.splitext(os.path.basename(vpath))[0]
        nn, _, slug = stem.partition("-")
        post = by_slug.get(slug)
        if not post:
            print("skip (no post):", stem)
            continue
        url = urls.get(slug)
        if not url:
            cat = post["category"] or "misc"
            url = f"{SITE_URL}/oshi-katsu-guide/{cat}/2026/12/21/{slug}.html"
        title = post["title"]
        yt_title = (title + " #Shorts")[:100]
        yt_desc = (post["desc"] + "\n\n記事はこちら: " + url +
                   "\n\n推し活手帳｜初心者のための推し活ガイド\n\nチャンネル登録をお願いします。")
        caption = (title + "\n\n" + post["desc"] + "\n\n記事はこちら: " + url +
                   "\n\n#推し活 #推し活手帳\n\nこの内容が気に入ったら「いいね」とフォローをお願いします。")
        rows.append({
            "video": stem + ".mp4",
            "thumbnail": os.path.join(m.OUT, "thumbs", stem + ".png"),
            "slug": slug,
            "article_url": url,
            "category": post["category"],
            "yt_title": yt_title,
            "yt_description": yt_desc,
            "yt_tags": ["推し活", "推し活手帳", "Shorts", CAT_LABEL.get(post["category"], "")],
            "instagram_caption": caption,
            "tiktok_caption": title + " #推し活 #推し活手帳\n\nこの内容が気に入ったら「いいね」とフォローをお願いします。",
        })
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(rows, f, ensure_ascii=False, indent=1)
    print("wrote", OUT, len(rows))


if __name__ == "__main__":
    main()
