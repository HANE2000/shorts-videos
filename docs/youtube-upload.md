# YouTube への予約投稿(YouTube Data API)

`queue/` に指示ファイル(JSON)を置いて main に push すると、GitHub Actions が
YouTube Data API v3 の `videos.insert` でアップロードし、公開を予約します。
標準の枠は1日100本です。成功した指示ファイルは動画IDつきで `uploaded/` に移ります。

## 指示ファイルの形

`queue/2026-12-14-1800-colored-pencil.json`

```json
{
  "video": "videos/2026-12-14-1800-colored-pencil.mp4",
  "title": "色鉛筆が丸い本当の理由",
  "description": "説明文\n\n#雑学 #shorts",
  "tags": ["色鉛筆", "雑学"],
  "categoryId": "27",
  "publishAt": "2026-12-14T18:00:00+09:00",
  "madeForKids": false
}
```

- `publishAt` はタイムゾーンつきで、実行時刻より5分以上先にします。過ぎているとその1本は失敗し、`queue/` に残ります。
- `publishAt` を省くと非公開のままアップロードします。
- 動画ファイルと指示ファイルは同じ push に入れます。

## 最初の設定(1回だけ)

1. Google Cloud コンソールでプロジェクトを作り、「YouTube Data API v3」と「YouTube Analytics API」を有効にする。
2. 「OAuth 同意画面」をユーザーの種類「外部」で作り、公開ステータスを「本番環境」にする。
   「テスト」のままだとリフレッシュトークンが7日で切れます。
3. 「認証情報」で OAuth クライアント ID(種類:デスクトップ アプリ)を作り、JSON をダウンロードする。
4. 自分のパソコンで `python scripts/get_refresh_token.py client_secret.json --set-secrets` を実行し、
   チャンネルを持つ Google アカウントで許可する。GitHub CLI (`gh`) が3つの値
   (`YT_CLIENT_ID` `YT_CLIENT_SECRET` `YT_REFRESH_TOKEN`) をこのリポジトリの Actions secrets に直接登録する。
5. `gh` を使わない場合は `--set-secrets` を外して実行し、表示された3つの値を
   Settings > Secrets and variables > Actions に手で登録する。

JSON ファイルとトークンはリポジトリに入れません。
