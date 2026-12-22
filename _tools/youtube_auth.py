# -*- coding: utf-8 -*-
"""推し活手帳チャンネル用の YouTube OAuth トークンを作る（初回のみ）。

事前に ~/.config/oshi-katsu-youtube/client_secrets.json を用意しておく。
実行すると同意用 URL が表示されるので、ログイン済みの実ブラウザで開き、
「推し活手帳」のブランドアカウントを選んで許可する。
"""
import os
import sys

os.environ["YOUTUBE_CLIENT_SECRETS"] = os.path.expanduser(r"~\.config\oshi-katsu-youtube\client_secrets.json")
sys.path.insert(0, r"C:\Users\chi\Downloads\blog-videos\youtube-upload")

import upload_to_youtube as up

CHANNEL_ID = "UC3YP1oS_ab3CuvGdO7x6Vlg"  # 推し活手帳

secrets = up.find_client_secrets()
print("Using secrets:", secrets, flush=True)
svc = up.get_authenticated_service(secrets)
print("AUTH_DONE", flush=True)
channel = up.verify_channel(svc, CHANNEL_ID)
print("CHANNEL_OK", channel, flush=True)
