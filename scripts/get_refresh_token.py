#!/usr/bin/env python3
"""自分のパソコンで1回だけ実行して、リフレッシュトークンを取得する。

使い方:
    pip install google-auth-oauthlib
    python scripts/get_refresh_token.py path/to/client_secret.json --set-secrets

ブラウザが開くので、チャンネルを持つGoogleアカウントで許可する。
--set-secrets をつけると、GitHub CLI (gh) で3つの値をリポジトリの Actions secrets に直接登録する
(値は画面に表示しない)。つけない場合は値を表示するので、手で登録する。
client_secret.json とトークンはコミットしない。
"""
import argparse
import json
import shutil
import subprocess
import sys

from google_auth_oauthlib.flow import InstalledAppFlow

REPO = "HANE2000/shorts-videos"
SCOPES = [
    "https://www.googleapis.com/auth/youtube.upload",       # アップロード
    "https://www.googleapis.com/auth/youtube.readonly",      # 動画一覧の読み取り(分析用)
    "https://www.googleapis.com/auth/yt-analytics.readonly", # YouTube Analytics(分析用)
]

parser = argparse.ArgumentParser(description="YouTube アップロード用のリフレッシュトークンを取得する")
parser.add_argument("client_secret", help="Google Cloud からダウンロードした client_secret_*.json")
parser.add_argument("--set-secrets", action="store_true", help="gh で GitHub の Actions secrets に直接登録する")
parser.add_argument("--repo", default=REPO)
args = parser.parse_args()

if args.set_secrets and not shutil.which("gh"):
    sys.exit("gh (GitHub CLI) が見つかりません。https://cli.github.com/ から入れて `gh auth login` するか、--set-secrets なしで実行してください")

flow = InstalledAppFlow.from_client_secrets_file(args.client_secret, SCOPES)
creds = flow.run_local_server(port=0, access_type="offline", prompt="consent")
if not creds.refresh_token:
    sys.exit("リフレッシュトークンが返りませんでした。もう一度実行し、すべての権限を許可してください")
info = json.load(open(args.client_secret))["installed"]
values = {
    "YT_CLIENT_ID": info["client_id"],
    "YT_CLIENT_SECRET": info["client_secret"],
    "YT_REFRESH_TOKEN": creds.refresh_token,
}

if args.set_secrets:
    for name, value in values.items():
        # 値は標準入力で渡し、コマンドライン引数や画面に出さない
        subprocess.run(["gh", "secret", "set", name, "--repo", args.repo], input=value, text=True, check=True)
        print(f"登録しました: {name}")
else:
    for name, value in values.items():
        print(f"{name} = {value}")
