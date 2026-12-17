import importlib, json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
import render

READ = {
 "CI/CD": "シーアイ シーディー", "CI": "シーアイ", "CD": "シーディー", "lint": "リント", "Gradle": "グレイドル",
 "GitHub Actions": "ギットハブ アクションズ", "GitHub": "ギットハブ", "workflow": "ワークフロー", "job": "ジョブ",
 "step": "ステップ", "runner": "ランナー", "secrets": "シークレッツ", "Base64": "ベースろくじゅうよん",
 "APIレベル": "エーピーアイレベル", "APIキー": "エーピーアイキー", "API": "エーピーアイ", "APK": "エーピーケー",
 "Play App Signing": "プレイ アップ サイニング", "App Bundle": "アップ バンドル", "App Startup": "アップ スタートアップ",
 "versionCode": "バージョンコード", "versionName": "バージョンネーム", "ID": "アイディー", "HTML": "エイチティーエムエル",
 "UI": "ユーアイ", "ViewModel": "ビューモデル", "Compose": "コンポーズ", "Hilt": "ヒルト", "StrictMode": "ストリクトモード",
 "ANR": "エーエヌアール", "Android vitals": "アンドロイド バイタルズ", "Android Studio": "アンドロイド スタジオ", "Android": "アンドロイド",
 "Google Play": "グーグル プレイ", "Google": "グーグル", "Play": "プレイ", "Doze": "ドーズ", "TTID": "ティーティーアイディー",
 "TTFD": "ティーティーエフディー", "Dispatcher": "ディスパッチャー", "JankStats": "ジャンクスタッツ", "R8": "アールエイト",
 "keep": "キープ", "Kotlin": "コトリン", "Java": "ジャバ", "Coil": "コイル", "Glide": "グライド", "IO": "アイオー",
 "Macrobenchmark": "マクロベンチマーク", "Flow": "フロー", "List": "リスト", "stable": "ステイブル", "unstable": "アンステイブル",
 "Modifier": "モディファイア", "KB": "キロバイト", "MB": "メガバイト", "GB": "ギガバイト", "Wi-Fi": "ワイファイ",
 "SavedStateHandle": "セーブド ステート ハンドル", "internal": "インターナル", "DI": "ディーアイ", "OK": "オーケー", "4分の1": "よんぶんのいち", "縦横": "たてよこ",
}

VOICE = '音声:HTS Voice "Mei"(MMDAgent Project Team / 名古屋工業大学)CC BY 3.0 https://creativecommons.org/licenses/by/3.0/'


def main(modname, start_no, repo, only=None):
    m = importlib.import_module(modname)
    report = []
    for i, v in enumerate(m.VIDEOS):
        no = start_no + i
        if only and no not in only:
            continue
        v = dict(v, no=no)
        slug = v["slug"]
        out = os.path.join(repo, "videos", "coding", slug + ".mp4")
        total, says, imgs = render.build(v, READ, out)
        left = [s for s in says if re.search(r"[A-Za-z]", s)]
        title = f"{v['title']}|1分コーディング解説 #{no}"
        desc = (f"Androidアプリ開発の基本を、1本1概念・約1分で確かめ直すシリーズの第{no}回です({m.SERIES})。\n\n出典:\n"
                + "\n".join(v["src"]) + f"\n\n{VOICE}\n\n{m.HASHTAG}")
        job = {"video": f"videos/coding/{slug}.mp4", "title": title, "description": desc,
               "tags": m.BASETAGS[:3] + v["tags"] + m.BASETAGS[3:], "categoryId": "27", "privacyStatus": "private", "madeForKids": False}
        with open(os.path.join(repo, "queue", f"coding-{slug}.json"), "w") as f:
            json.dump(job, f, ensure_ascii=False, indent=2); f.write("\n")
        nchar = sum(len(s[1]) for s in v["scenes"])
        report.append((no, slug, round(total, 1), nchar, len(title), left, imgs))
        print(no, slug, f"{total:.1f}s", nchar, "LEFT:" + " / ".join(left) if left else "", flush=True)
    return report


if __name__ == "__main__":
    only = set(int(x) for x in sys.argv[4].split(",")) if len(sys.argv) > 4 else None
    main(sys.argv[1], int(sys.argv[2]), sys.argv[3], only)
