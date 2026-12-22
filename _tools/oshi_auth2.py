import os
import sys
import webbrowser

os.environ["YOUTUBE_CLIENT_SECRETS"] = os.path.expanduser(r"~\.config\oshi-katsu-youtube\client_secrets.json")
sys.path.insert(0, r"C:\Users\chi\Downloads\blog-videos\youtube-upload")

import upload_to_youtube as up

_real_open = webbrowser.open


def _print_url(url, *args, **kwargs):
    print("AUTH_URL " + url, flush=True)
    return True


webbrowser.open = _print_url

secrets = up.find_client_secrets()
print("Using secrets:", secrets, flush=True)
svc = up.get_authenticated_service(secrets)
print("AUTH_DONE", flush=True)
channel = up.verify_channel(svc, "UC3YP1oS_ab3CuvGdO7x6Vlg")
print("CHANNEL_OK", channel, flush=True)
