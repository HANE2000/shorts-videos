CI = "https://developer.android.com/training/testing/continuous-integration"
LINT = "https://developer.android.com/studio/write/lint"
GMD = "https://developer.android.com/studio/test/managed-devices"
GHA = "https://docs.github.com/en/actions/get-started/understand-github-actions"
SEC = "https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/use-secrets"
CACHE = "https://docs.github.com/en/actions/reference/workflows-and-actions/dependency-caching"
OPT = "https://developer.android.com/build/optimize-your-build"
GBC = "https://docs.gradle.org/current/userguide/build_cache.html"
VAR = "https://developer.android.com/build/build-variants"
SIGN = "https://developer.android.com/studio/publish/app-signing"
VER = "https://developer.android.com/studio/publish/versioning"
AAB = "https://developer.android.com/guide/app-bundle"
TRK = "https://support.google.com/googleplay/android-developer/answer/9845334"
ROLL = "https://support.google.com/googleplay/android-developer/answer/6346149"
PAPI = "https://developer.android.com/google/play/developer-api"
FAD = "https://firebase.google.com/docs/app-distribution/android/distribute-gradle"

SERIES = "CI/CD編"
HASHTAG = "#Android #Kotlin #CICD"
BASETAGS = ["Android", "Kotlin", "CI/CD", "Android開発", "1分コーディング解説"]

VIDEOS = [
 dict(slug="cicd-01-what-is-ci", title="CIは何を自動でやるのか", tags=["継続的インテグレーション", "CI"], src=[CI], scenes=[
  ("CIって、何をするもの?", "CIは、継続的インテグレーションの略。ひと言で言うと、確かめる作業の自動化です。", ("big", "CI", "Continuous Integration")),
  ("こまめにまとめる", "チームの変更を、こまめに1つの場所へまとめます。", ("flow", ["Aさんの変更", "Bさんの変更", "中央のリポジトリ"])),
  ("そのたびに自動で確かめる", "そして、まとめるたびに、ビルドとテストを自動で走らせます。", ("flow", ["変更をまとめる", "自動でビルド", "自動でテスト"])),
  ("自動化するもの", "自動にするのは、ビルド、リント、手元で動くテスト、端末で動くテストなどです。", ("list", "blue", ["ビルド", "lint", "ローカルテスト", "端末でのテスト"])),
  ("なぜ要るのか", "人が毎回手で確かめると、いつか抜けます。機械なら、毎回同じ手順で確かめます。", ("vs", "手で確かめる:いつか抜ける", "自動で確かめる:毎回同じ")),
  ("壊れたらすぐ分かる", "壊れたことが、変更の直後に分かる。だから、原因を探す範囲が小さくて済みます。", ("box", "green", "壊れた変更がすぐ分かる")),
  ("まとめ", "CIは、まとめるたびに自動で確かめる習慣です。", ("box", "blue", "まとめるたびに\n自動で確かめる")),
 ]),
 dict(slug="cicd-02-first-two-commands", title="CIの最初の2行", tags=["Gradle", "CI"], src=[CI], scenes=[
  ("最初に何を自動にする?", "CIを始めるとき、最初に自動にするのは、2つだけで十分です。", ("big", "2つ", "ビルドとテスト")),
  ("公式の例もこの2つ", "アンドロイドの公式の説明でも、例に出てくるコマンドは、この2つです。", ("list", "blue", ["ビルド", "ローカルテスト"])),
  ("1つ目はビルド", "1つ目は、ビルド。コードが組み立てられるかを確かめます。", ("code", "./gradlew build")),
  ("2つ目はローカルテスト", "2つ目は、ローカルテスト。端末なしで、手元のマシンで動くテストです。", ("code", "./gradlew test")),
  ("端末が要らないから速い", "エミュレータも実機も要らないので、速く終わります。", ("vs", "端末でのテスト:準備が重い", "ローカルテスト:すぐ終わる")),
  ("まずここから", "まずは、この2つを、変更のたびに走らせます。", ("flow", ["変更", "build", "test"])),
  ("あとから足す", "リントや、端末でのテストは、あとから足していけます。", ("list", "gray", ["lint", "端末でのテスト", "性能の計測"])),
  ("まとめ", "CIの出発点は、ビルドとローカルテストの2行です。", ("code", "./gradlew build\n./gradlew test")),
 ]),
 dict(slug="cicd-03-lint-in-ci", title="lintは自分で呼ばないと走らない", tags=["lint", "Android Lint"], src=[LINT], scenes=[
  ("lintは、いつ走る?", "リントは、コードの問題を、動かさずに見つける道具です。", ("box", "blue", "lint:動かさずに\n問題を見つける")),
  ("ビルドでは走らない", "ただし、ビルドのたびに自動で走るわけではありません。", ("vs", "ビルドすれば lint も走る", "lint は別に呼ぶ")),
  ("CIで呼ぶ", "だから、CIの中で、はっきり呼び出します。", ("code", "./gradlew lint")),
  ("エラーで止まる", "エラーが見つかると、ビルドを止める設定が、最初から有効です。", ("code", "lint {\n  abortOnError = true\n}")),
  ("結果はレポートで見る", "結果は、HTMLのレポートに出ます。CIの成果物として残せます。", ("box", "gray", "lint-results-debug.html"), "結果は、エイチティーエムエルのレポートに出ます。シーアイの成果物として残せます。"),
  ("なぜCIで回すのか", "手元で流し忘れても、CIが毎回見つけてくれます。", ("flow", ["変更", "CIで lint", "問題を報告"])),
  ("まとめ", "リントは、自分で呼ぶ。CIに入れておけば、流し忘れがなくなります。", ("box", "green", "lint は CI で必ず呼ぶ")),
 ]),
 dict(slug="cicd-04-lint-baseline", title="古い警告はベースラインで棚上げする", tags=["lint", "baseline"], src=[LINT], scenes=[
  ("警告が多すぎて入れられない", "途中からリントを入れると、古い警告が山ほど出ます。", ("big", "警告 500件", "途中から入れたとき")),
  ("全部直すまで待つ?", "全部直すまでCIに入れない。それでは、新しい問題も増え続けます。", ("vs", "全部直してから入れる", "今ある分は棚上げして入れる")),
  ("ベースライン", "そこで使うのが、ベースライン。今ある問題を、ファイルに記録します。", ("code", "lint {\n  baseline = file(\"lint-baseline.xml\")\n}")),
  ("最初の実行で記録", "最初の実行で、今の問題が記録されます。", ("flow", ["最初の実行", "今の問題を記録"])),
  ("次からは新しい分だけ", "次の実行からは、新しく増えた問題だけが報告されます。", ("vs", "古い問題:報告しない", "新しい問題:報告する")),
  ("少しずつ減らす", "記録した古い問題は、あとから少しずつ直していけます。", ("box", "blue", "古い分は少しずつ直す")),
  ("まとめ", "ベースラインは、今ある問題を棚上げして、これ以上増やさない仕組みです。", ("box", "green", "これ以上増やさない")),
 ]),
 dict(slug="cicd-05-managed-devices", title="CIのエミュレータはGradleに任せる", tags=["Gradle Managed Devices", "エミュレータ", "テスト"], src=[GMD], scenes=[
  ("CIで端末のテストは大変", "端末で動くテストをCIで回すには、エミュレータの準備が要ります。", ("list", "red", ["エミュレータを作る", "起動を待つ", "終わったら片づける"])),
  ("Gradleに書く", "この準備を、ビルドの設定に書いて、グレイドルに任せられます。", ("box", "blue", "Gradle Managed Devices")),
  ("設定の例", "端末の名前、APIレベル、使うイメージを書きます。", ("code", "managedDevices {\n  localDevices {\n    create(\"pixel2api30\") {\n      device = \"Pixel 2\"\n      apiLevel = 30\n      systemImageSource = \"aosp-atd\"\n    }\n  }\n}")),
  ("作って、動かして、片づける", "グレイドルが、端末を作り、テストを動かし、終わったら片づけます。", ("flow", ["端末を作る", "テストを動かす", "片づける"])),
  ("テスト用の軽いイメージ", "ATDという、テスト用に軽くしたイメージも選べます。", ("box", "gray", "ATD:自動テスト用の\n軽いイメージ"), "エーティーディーという、テスト用に軽くしたイメージも選べます。"),
  ("どこでも同じ端末", "設定がコードにあるので、手元でもCIでも、同じ端末でテストできます。", ("vs", "人ごとに違うエミュレータ", "設定に書いた同じ端末")),
  ("まとめ", "CIのエミュレータは、ビルドの設定に書いて、グレイドルに任せます。", ("box", "green", "端末の準備も\nビルドの設定に書く")),
 ]),
 dict(slug="cicd-06-heavy-checks-nightly", title="重い計測は毎回やらない", tags=["ベンチマーク", "CI"], src=[CI], scenes=[
  ("全部を毎回やる?", "CIで確かめたいことは多い。でも、全部を毎回やると、待ち時間が長くなります。", ("big", "待ち時間", "変更のたびに全部?")),
  ("軽いものは毎回", "ビルドや、ローカルテストのような軽いものは、変更のたびに走らせます。", ("list", "green", ["ビルド", "lint", "ローカルテスト"])),
  ("重いものがある", "一方、性能を測るベンチマークは、実機が要り、時間もかかります。", ("list", "red", ["実機が要る", "時間がかかる"])),
  ("定期的に回す", "こういう重い確認は、変更のたびではなく、夜間などの定期ビルドで回します。", ("vs", "変更のたびに計測", "夜間の定期ビルドで計測")),
  ("2段に分ける", "つまり、CIを、毎回の軽い確認と、定期の重い確認の、2段に分けます。", ("flow", ["毎回:軽い確認", "定期:重い確認"], ["green", "blue"])),
  ("なぜ分けるのか", "毎回の待ち時間が短いと、こまめに変更をまとめやすくなります。", ("box", "blue", "待ち時間が短いほど\nこまめにまとめられる")),
  ("まとめ", "軽い確認は毎回、重い計測は定期的に。これがCIの組み立て方です。", ("box", "green", "軽いものは毎回\n重いものは定期")),
 ]),
 dict(slug="cicd-07-github-actions-terms", title="workflow・job・step・runner", tags=["GitHub Actions", "workflow"], src=[GHA], scenes=[
  ("4つの言葉", "GitHub Actionsには、覚える言葉が4つあります。", ("list", "blue", ["workflow", "job", "step", "runner"])),
  ("workflow", "workflowは、自動で動く処理のまとまり。リポジトリの決まったフォルダに置きます。", ("code", ".github/workflows/build.yml")),
  ("きっかけはイベント", "workflowは、プッシュなどの出来事をきっかけに、動き出します。", ("flow", ["出来事(イベント)", "workflow が動く"])),
  ("job と step", "workflowの中にjobがあり、jobの中にstepが並びます。", ("flow", ["workflow", "job", "step"], ["blue", "blue", "blue"])),
  ("step は上から順に", "stepは、上から順に実行される、1つ1つの作業です。", ("list", "gray", ["コードを取り出す", "ビルドする", "テストする"])),
  ("runner", "runnerは、jobを実行するマシン。リナックス、ウィンドウズ、マックから選べます。", ("list", "gray", ["Ubuntu Linux", "Windows", "macOS"])),
  ("まとめ", "出来事がworkflowを動かし、runnerの上で、jobがstepを順に実行します。", ("flow", ["イベント", "workflow", "runner で job", "step を順に"])),
 ]),
 dict(slug="cicd-08-secrets", title="鍵はリポジトリに置かずsecretsで渡す", tags=["GitHub Actions", "secrets", "キーストア"], src=[SEC], scenes=[
  ("鍵をどこに置く?", "署名の鍵や、パスワード。CIで使うとき、どこに置きますか。", ("list", "gray", ["署名の鍵", "パスワード", "APIキー"])),
  ("リポジトリには置かない", "リポジトリに入れると、中を見られる人、全員に見えてしまいます。", ("box", "red", "リポジトリに置く:\n見える人全員に見える")),
  ("secrets に入れる", "GitHub Actionsでは、secretsという保管場所に入れます。", ("box", "blue", "secrets:暗号化して保管")),
  ("実行のときだけ渡す", "workflowからは、名前で呼び出します。値は、実行のときだけ渡されます。", ("code", "${{ secrets.KEYSTORE_PASSWORD }}")),
  ("フォークには渡らない", "フォークから動いたworkflowには、secretsは渡りません。", ("vs", "フォークからの実行", "secrets は渡らない")),
  ("Base64は暗号ではない", "鍵のファイルは、Base64の文字にして入れられます。ただし、Base64は暗号化ではありません。", ("vs", "Base64 = 暗号化", "Base64 = 文字への変換")),
  ("まとめ", "鍵はリポジトリに置かず、secretsに入れて、実行のときだけ渡します。", ("box", "green", "鍵は secrets へ")),
 ]),
 dict(slug="cicd-09-dependency-cache", title="依存のダウンロードはキャッシュする", tags=["GitHub Actions", "キャッシュ", "Gradle"], src=[CACHE], scenes=[
  ("CIは毎回まっさら", "CIのマシンは、毎回、まっさらな状態で始まります。", ("box", "gray", "毎回まっさらなマシン")),
  ("毎回ダウンロード", "そのままだと、ライブラリを、毎回ダウンロードし直すことになります。", ("flow", ["実行のたびに", "全部ダウンロード"], ["gray", "red"])),
  ("キャッシュで使い回す", "そこで、ダウンロードしたものを保存して、次の実行で使い回します。", ("flow", ["1回目:保存する", "2回目:取り出す"], ["blue", "green"])),
  ("Gradle用の道具", "グレイドルには専用の道具があり、キャッシュが最初から有効です。", ("code", "uses: gradle/actions/setup-gradle")),
  ("期限と上限", "7日間使われないキャッシュは消えます。上限は、標準で10ギガバイトです。", ("list", "gray", ["7日使わないと削除", "標準の上限 10 GB"])),
  ("機密は入れない", "注意が1つ。キャッシュに、鍵やパスワードを入れてはいけません。", ("box", "red", "キャッシュに機密を入れない")),
  ("まとめ", "依存はキャッシュして使い回す。機密は入れない。これでCIが速くなります。", ("box", "green", "使い回して速くする")),
 ]),
 dict(slug="cicd-10-gradle-caches", title="ビルドを速くする2つのキャッシュ", tags=["Gradle", "ビルドキャッシュ", "構成キャッシュ"], src=[OPT, GBC], scenes=[
  ("ビルドが遅い", "ビルドが遅い。グレイドルには、使い回しの仕組みが2つあります。", ("big", "2つ", "のキャッシュ")),
  ("ビルドの2つの段階", "グレイドルは、まず何をするかを決め、それからタスクを実行します。", ("flow", ["何をするか決める", "タスクを実行する"], ["blue", "blue"])),
  ("構成キャッシュ", "1つ目は、構成キャッシュ。何をするか決めた結果を、使い回します。", ("code", "org.gradle.configuration-cache=true")),
  ("ビルドキャッシュ", "2つ目は、ビルドキャッシュ。タスクの出力を、使い回します。", ("code", "org.gradle.caching=true")),
  ("入力が同じなら取り出す", "入力が同じタスクは、実行せずに、前の出力を取り出します。", ("vs", "毎回コンパイルする", "同じ入力なら取り出す")),
  ("CIでの使い方", "CIが共有のキャッシュに書き込み、開発者は読むだけ、という使い方が勧められています。", ("flow", ["CI:書き込む", "開発者:読むだけ"], ["blue", "green"])),
  ("まとめ", "決めた結果を使い回す構成キャッシュ。出力を使い回すビルドキャッシュ。この2つです。", ("list", "green", ["構成キャッシュ", "ビルドキャッシュ"])),
 ]),
 dict(slug="cicd-11-build-variants", title="環境の違いはビルドバリアントで分ける", tags=["ビルドバリアント", "productFlavors", "buildTypes"], src=[VAR], scenes=[
  ("開発用と本番用", "開発用と本番用で、接続先やアプリの名前を変えたい。どこで分けますか。", ("vs", "開発用のアプリ", "本番用のアプリ")),
  ("コードで分岐しない", "コードの中で分岐させると、本番に開発用の処理が混ざります。", ("box", "red", "if (開発用) { … }")),
  ("ビルドの設定で分ける", "アンドロイドでは、ビルドの設定で分けます。これがビルドバリアントです。", ("box", "blue", "ビルドバリアント")),
  ("2つの軸の組み合わせ", "ビルドタイプと、プロダクトフレーバー。この2つの組み合わせで決まります。", ("flow", ["buildTypes:debug / release", "productFlavors:demo / full"], ["blue", "blue"])),
  ("組み合わせの名前", "たとえば、デモのデバッグ版、という1つの組み合わせができます。", ("big", "demoDebug", "flavor + build type")),
  ("同じ端末に両方入れる", "アプリのIDに接尾辞を付ければ、開発用と本番用を、同じ端末に入れられます。", ("code", "applicationIdSuffix = \".debug\"")),
  ("まとめ", "環境の違いは、コードの分岐ではなく、ビルドバリアントで作ります。", ("box", "green", "違いはビルドの設定で")),
 ]),
 dict(slug="cicd-12-two-keys", title="鍵は2本ある", tags=["アプリ署名", "Play App Signing", "アップロード鍵"], src=[SIGN], scenes=[
  ("署名の鍵をなくしたら", "アプリの署名の鍵は、そのアプリの更新を出せる人の証明。なくすと困る、大事な鍵です。", ("box", "red", "署名の鍵:なくすと困る")),
  ("今は鍵が2本", "今の仕組みでは、鍵は2本あります。", ("list", "blue", ["アプリ署名鍵", "アップロード鍵"])),
  ("アプリ署名鍵", "アプリ署名鍵は、端末に届くアプリに署名する鍵。アプリが続く限り、変わりません。", ("box", "blue", "アプリ署名鍵:\nずっと変わらない")),
  ("Googleが預かる", "この鍵は、グーグルが預かって管理します。これがPlay App Signingです。", ("box", "gray", "Play App Signing")),
  ("アップロード鍵", "手元に持つのは、アップロード鍵。プレイに上げる前に、これで署名します。", ("flow", ["アップロード鍵で署名", "Play に上げる", "Play がアプリ署名鍵で署名"])),
  ("なくしても戻せる", "アップロード鍵は、なくしても、リセットを申請できます。", ("vs", "アップロード鍵をなくした", "リセットを申請できる")),
  ("まとめ", "大事な鍵はグーグルが預かり、手元にはアップロード鍵を持つ。だから、CIに置くのはアップロード鍵です。", ("box", "green", "CI に置くのは\nアップロード鍵")),
 ]),
 dict(slug="cicd-13-version-code", title="versionCodeは必ず増やす", tags=["versionCode", "versionName", "バージョン"], src=[VER], scenes=[
  ("バージョンは2つある", "アプリのバージョンには、2つの値があります。", ("list", "blue", ["versionCode", "versionName"])),
  ("versionName は表示用", "versionNameは、ユーザーに見える文字。好きな形で書けます。", ("big", "1.4.2", "versionName")),
  ("versionCode は整数", "versionCodeは、システムが新旧を比べるための、正の整数です。", ("big", "142", "versionCode")),
  ("必ず増やす", "リリースのたびに、必ず増やします。", ("flow", ["141", "142", "143"], ["gray", "gray", "blue"])),
  ("増やさないとどうなる", "使った番号では、プレイに上げられません。小さい番号のアプリは、端末にも入りません。", ("list", "red", ["同じ番号:上げられない", "小さい番号:入らない"])),
  ("上限がある", "上限は、21億。日付や連番で作るときは、この範囲に収めます。", ("big", "2100000000", "versionCode の上限")),
  ("まとめ", "versionCodeは、必ず増やす整数。CIで自動で増やす仕組みにしておくと、付け忘れません。", ("box", "green", "versionCode は必ず増やす")),
 ]),
 dict(slug="cicd-14-app-bundle", title="PlayにはApp Bundleで上げる", tags=["Android App Bundle", "AAB", "Google Play"], src=[AAB], scenes=[
  ("何を上げるのか", "グーグルプレイに上げるのは、APKではなく、App Bundleです。", ("vs", "APK を上げる", "App Bundle を上げる")),
  ("APKとの違い", "APKは、端末にそのまま入るファイル。App Bundleは、公開のための形式です。", ("list", "gray", ["APK:端末に入るファイル", "App Bundle:公開用の形式"])),
  ("APKはPlayが作る", "App Bundleから、プレイが、端末ごとのAPKを作って署名します。", ("flow", ["App Bundle", "Play が APK を作る", "端末に届く"])),
  ("端末に合う分だけ", "端末には、その端末に合う部品だけが届きます。", ("vs", "全部入りの APK", "その端末に合う分だけ")),
  ("だから小さくなる", "その端末に要らない部品が省かれるので、ダウンロードが小さくなります。", ("box", "green", "ダウンロードが小さくなる")),
  ("新しいアプリは必須", "2021年8月から、新しいアプリは、App Bundleでの公開が必須です。", ("big", "2021年8月", "新規アプリは必須")),
  ("まとめ", "開発者はApp Bundleを1つ上げる。端末ごとのAPKは、プレイが作ります。", ("box", "blue", "1つ上げれば\nPlay が作り分ける")),
 ]),
 dict(slug="cicd-15-tracks-and-rollout", title="いきなり全員に出さない", tags=["Google Play", "段階的公開", "内部テスト"], src=[TRK, ROLL], scenes=[
  ("全員に一度に出す?", "新しい版を、全員に一度に出す。問題があったとき、全員が影響を受けます。", ("box", "red", "一度に全員 = 影響も全員")),
  ("まずテスト用の配信先", "プレイには、テスト用の配信先があります。", ("list", "blue", ["内部テスト", "クローズドテスト", "オープンテスト"])),
  ("内部テスト", "内部テストは、最大100人まで。数分で届くので、まずここで確かめます。", ("big", "最大100人", "内部テスト")),
  ("段階的公開", "本番では、段階的公開が使えます。一部のユーザーにだけ更新を出し、少しずつ広げます。", ("flow", ["一部のユーザー", "割合を増やす", "全員"])),
  ("途中で止められる", "問題が見つかったら、公開を止められます。まだ受け取っていない人には、配られません。", ("vs", "問題が見つかった", "公開を止める")),
  ("更新にだけ使える", "段階的公開は、更新のための仕組み。最初の公開には使えません。", ("box", "gray", "段階的公開は更新のみ")),
  ("まとめ", "テストで確かめ、本番は少しずつ広げる。問題があれば止める。これが配信の基本です。", ("flow", ["内部テスト", "段階的公開", "全員"])),
 ]),
 dict(slug="cicd-16-commit-to-release", title="コミットから配信までを1分で", tags=["CI/CD", "GitHub Actions", "Google Play"], src=[CI, GHA, PAPI, FAD], scenes=[
  ("全体の流れ", "コードの変更が、ユーザーに届くまで。全体の流れを、1本でつなぎます。", ("flow", ["コードの変更", "ユーザーに届く"])),
  ("変更を出す", "変更を出すと、CIが動きます。ビルド、リント、テストが、自動で走ります。", ("flow", ["プルリクエスト", "build / lint / test"])),
  ("通ったらまとめる", "すべて通ったら、変更を本線にまとめます。", ("vs", "失敗:まとめない", "成功:本線にまとめる")),
  ("リリース用にビルド", "本線では、リリース用にビルドします。番号を増やし、アップロード鍵で署名します。", ("list", "blue", ["versionCode を増やす", "App Bundle を作る", "アップロード鍵で署名"])),
  ("テスト用に配る", "できたものを、内部テストなどの配信先へ、自動で届けます。", ("list", "gray", ["Google Play Developer API", "Firebase App Distribution"])),
  ("本番は少しずつ", "確かめたら、本番へ。段階的公開で、少しずつ広げます。", ("flow", ["内部テスト", "段階的公開", "全員"])),
  ("まとめ", "確かめる所までがCI。届ける所までがCD。どちらも、人の手順を、機械の手順に置き換えます。", ("flow", ["CI:確かめる", "CD:届ける"], ["blue", "green"])),
 ]),
]
