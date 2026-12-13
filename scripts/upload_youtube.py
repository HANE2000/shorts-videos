#!/usr/bin/env python3
"""queue/*.json に書かれた動画を YouTube Data API v3 (videos.insert) でアップロードする。

認証は環境変数 YT_CLIENT_ID / YT_CLIENT_SECRET / YT_REFRESH_TOKEN (OAuth 2.0 のリフレッシュトークン)。
成功した指示ファイルは動画IDを書き足して uploaded/ に移す。失敗したものは queue/ に残す。
"""
from __future__ import annotations

import json
import os
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from googleapiclient.http import MediaFileUpload

ROOT = Path(__file__).resolve().parent.parent
QUEUE = ROOT / "queue"
DONE = ROOT / "uploaded"
TOKEN_URI = "https://oauth2.googleapis.com/token"
SCOPES = ["https://www.googleapis.com/auth/youtube.upload"]
MIN_LEAD = timedelta(minutes=5)  # 公開予約はこの時間以上先でなければ受け付けない


def client():
    missing = [k for k in ("YT_CLIENT_ID", "YT_CLIENT_SECRET", "YT_REFRESH_TOKEN") if not os.environ.get(k)]
    if missing:
        sys.exit(f"環境変数がありません: {', '.join(missing)}")
    creds = Credentials(
        token=None,
        refresh_token=os.environ["YT_REFRESH_TOKEN"],
        client_id=os.environ["YT_CLIENT_ID"],
        client_secret=os.environ["YT_CLIENT_SECRET"],
        token_uri=TOKEN_URI,
        scopes=SCOPES,
    )
    return build("youtube", "v3", credentials=creds, cache_discovery=False)


def build_body(job: dict) -> dict:
    title = job["title"].strip()
    if not title or len(title) > 100:
        raise ValueError("title は1〜100文字")
    status = {"selfDeclaredMadeForKids": bool(job.get("madeForKids", False))}
    publish_at = job.get("publishAt")
    if publish_at:
        when = datetime.fromisoformat(publish_at)
        if when.tzinfo is None:
            raise ValueError("publishAt にはタイムゾーンが必要 (例 2026-12-14T18:00:00+09:00)")
        if when - datetime.now(timezone.utc) < MIN_LEAD:
            raise ValueError(f"publishAt ({publish_at}) を過ぎているか近すぎます。時刻を直してください")
        # 公開予約は privacyStatus=private と publishAt の組み合わせで指定する
        status["privacyStatus"] = "private"
        status["publishAt"] = when.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    else:
        status["privacyStatus"] = job.get("privacyStatus", "private")
    return {
        "snippet": {
            "title": title,
            "description": job.get("description", ""),
            "tags": job.get("tags", []),
            "categoryId": str(job.get("categoryId", "27")),
            "defaultLanguage": job.get("language", "ja"),
            "defaultAudioLanguage": job.get("language", "ja"),
        },
        "status": status,
    }


def upload(youtube, job: dict) -> str:
    video = ROOT / job["video"]
    if not video.is_file():
        raise FileNotFoundError(f"動画がありません: {job['video']}")
    body = build_body(job)
    media = MediaFileUpload(str(video), mimetype="video/mp4", chunksize=-1, resumable=True)
    request = youtube.videos().insert(part="snippet,status", body=body, media_body=media)
    response = None
    while response is None:
        _, response = request.next_chunk(num_retries=3)
    return response["id"]


def main() -> int:
    jobs = sorted(QUEUE.glob("*.json"))
    if not jobs:
        print("queue/ に指示ファイルがありません")
        return 0
    youtube = client()
    DONE.mkdir(exist_ok=True)
    failed = 0
    for path in jobs:
        try:
            job = json.loads(path.read_text(encoding="utf-8"))
            video_id = upload(youtube, job)
        except HttpError as e:
            failed += 1
            print(f"::error file={path.name}::YouTube API エラー {e.resp.status}: {e.reason}")
            continue
        except Exception as e:  # 指示ファイルの不備など。ほかのファイルは続ける
            failed += 1
            print(f"::error file={path.name}::{e}")
            continue
        job["videoId"] = video_id
        job["url"] = f"https://www.youtube.com/watch?v={video_id}"
        job["uploadedAt"] = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        (DONE / path.name).write_text(json.dumps(job, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        path.unlink()
        print(f"OK {path.name} -> {job['url']} (公開: {job.get('publishAt', job.get('privacyStatus', 'private'))})")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
