#!/usr/bin/env python3
"""自分のパソコンで1回だけ実行して、リフレッシュトークンを取得する。

使い方:
    pip install google-auth-oauthlib
    python scripts/get_refresh_token.py path/to/client_secret.json

ブラウザが開くので、チャンネルを持つGoogleアカウントで許可する。
表示された3つの値を GitHub の Actions secrets に登録する。client_secret.json とトークンはコミットしない。
"""
import json
import sys

from google_auth_oauthlib.flow import InstalledAppFlow

SCOPES = [
    "https://www.googleapis.com/auth/youtube.upload",       # アップロード
    "https://www.googleapis.com/auth/youtube.readonly",      # 動画一覧の読み取り(分析用)
    "https://www.googleapis.com/auth/yt-analytics.readonly", # YouTube Analytics(分析用)
]

if len(sys.argv) != 2:
    sys.exit(__doc__)
flow = InstalledAppFlow.from_client_secrets_file(sys.argv[1], SCOPES)
creds = flow.run_local_server(port=0, access_type="offline", prompt="consent")
info = json.load(open(sys.argv[1]))["installed"]
print("YT_CLIENT_ID     =", info["client_id"])
print("YT_CLIENT_SECRET =", info["client_secret"])
print("YT_REFRESH_TOKEN =", creds.refresh_token)
