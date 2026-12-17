UIL = "https://developer.android.com/jetpack/guide/ui-layer"
OFF = "https://developer.android.com/topic/architecture/data-layer/offline-first"
SAVE = "https://developer.android.com/topic/libraries/architecture/saving-states"
COR = "https://developer.android.com/kotlin/coroutines/coroutines-best-practices"
LIFE = "https://developer.android.com/topic/libraries/architecture/coroutines"
MOD = "https://developer.android.com/topic/modularization/patterns"
HILT = "https://developer.android.com/training/dependency-injection/hilt-testing"
TD = "https://developer.android.com/training/testing/fundamentals/test-doubles"
SM = "https://developer.android.com/reference/android/os/StrictMode"
VIT = "https://developer.android.com/topic/performance/vitals"

SERIES = "堅牢性の設計編"
HASHTAG = "#Android #Kotlin #設計"
BASETAGS = ["Android", "Kotlin", "アーキテクチャ", "Android開発", "1分コーディング解説"]

VIDEOS = [
 dict(slug="robust-01-error-in-ui-state", title="エラーも画面の状態の1つ", tags=["UI状態", "エラー処理", "ViewModel"], src=[UIL], scenes=[
  ("失敗をどこで扱う?", "通信に失敗した。そのとき、画面には何を出しますか。", ("box", "red", "通信に失敗した")),
  ("エラーは特別扱いしがち", "エラーだけ、別の通り道で画面に届けたくなります。", ("vs", "データは状態で渡す", "エラーだけ別の道で渡す")),
  ("エラーも状態に入れる", "公式の勧めは、エラーも、画面の状態の1つとして持つことです。", ("code", "data class NewsUiState(\n  val userMessages: List<Message>\n)")),
  ("ViewModelで受け止める", "ViewModelで例外を受け止めて、状態を書き換えます。", ("code", "try { … }\ncatch (ioe: IOException) {\n  uiState = uiState.copy(\n    userMessages = …)\n}")),
  ("画面は状態を映すだけ", "画面は、状態を見て、メッセージを出すだけです。", ("flow", ["例外", "UI状態に入れる", "画面に表示"])),
  ("なぜ強いのか", "画面を回転しても、エラーの表示が消えません。状態として残っているからです。", ("box", "green", "回転しても消えない")),
  ("まとめ", "失敗は、投げっぱなしにせず、UIの状態に入れて表示します。", ("box", "blue", "エラーも UI 状態")),
 ]),
 dict(slug="robust-02-offline-first", title="画面は端末の中のデータだけを読む", tags=["オフラインファースト", "データ層", "Room"], src=[OFF], scenes=[
  ("電波がないと真っ白", "電波がないと、画面が真っ白。これを防ぐ設計があります。", ("box", "red", "通信できない = 何も出ない")),
  ("オフラインファースト", "オフラインファースト。通信がなくても、主な機能が動くアプリの作り方です。", ("box", "blue", "オフラインファースト")),
  ("情報源は端末の中", "ポイントは1つ。画面が読むのは、端末の中のデータだけにします。", ("flow", ["端末の中のデータ", "画面"])),
  ("通信は裏で更新する係", "通信は、端末の中のデータを、裏で新しくする係です。", ("flow", ["サーバー", "端末の中のデータ", "画面"])),
  ("だから表示できる", "だから、通信できないときも、前に保存したデータを表示できます。", ("vs", "サーバーから直接表示", "保存したデータを表示")),
  ("書き込みは3通り", "書き込みは、通信中だけ受ける、順番待ちにする、あとで送る、の3通りがあります。", ("list", "gray", ["オンラインのときだけ", "キューに積む", "あとで送る"])),
  ("まとめ", "端末の中を、唯一の情報源にする。それが、通信に左右されない設計です。", ("box", "green", "端末の中が唯一の情報源")),
 ]),
 dict(slug="robust-03-sync-conflict", title="同期がぶつかったらどうするか", tags=["同期", "オフラインファースト", "WorkManager"], src=[OFF], scenes=[
  ("両方で書き換えた", "端末とサーバー。両方で、同じデータが書き換わりました。どちらを残しますか。", ("vs", "端末:A に変更", "サーバー:B に変更")),
  ("これが競合", "これが、同期の競合です。オフラインで動くアプリでは、必ず起きます。", ("box", "red", "同期の競合")),
  ("決め方を先に決める", "大事なのは、起きたときの決め方を、先に決めておくことです。", ("box", "blue", "ルールを先に決める")),
  ("最後の書き込みが勝つ", "公式が挙げる方法は、最後の書き込みが勝つ。時刻の新しいほうを残します。", ("big", "Last write wins", "時刻の新しいほうを残す")),
  ("同期には2つの型", "同期のしかたは2つ。アプリから取りに行く型と、サーバーから知らせる型です。", ("list", "gray", ["取りに行く(Pull)", "知らせてもらう(Push)"])),
  ("失敗したらやり直す", "同期に失敗したら、あとでやり直します。通信できる状態を、実行の条件にできます。", ("flow", ["同期に失敗", "条件が整ったらやり直す"])),
  ("まとめ", "競合は必ず起きる。だから、どちらを残すかのルールを、設計の段階で決めます。", ("box", "green", "競合のルールは設計で決める")),
 ]),
 dict(slug="robust-04-process-death", title="ViewModelはプロセスの終了で消える", tags=["SavedStateHandle", "rememberSaveable", "ViewModel"], src=[SAVE], scenes=[
  ("ViewModelなら安心?", "ViewModelに入れておけば、状態は消えない。本当でしょうか。", ("box", "gray", "ViewModel に入れれば安心?")),
  ("回転には耐える", "画面の回転のような、構成の変更には耐えます。", ("box", "green", "画面の回転:残る")),
  ("プロセスの終了には耐えない", "でも、システムがプロセスを終了させると、ViewModelは消えます。", ("box", "red", "プロセスの終了:消える")),
  ("いつ起きるのか", "アプリが裏にいる間に、メモリが足りなくなったときなどに起きます。", ("flow", ["アプリを裏に回す", "メモリが足りない", "プロセスが終了"])),
  ("保存された状態を使う", "これに耐えるのが、保存された状態の仕組みです。", ("list", "blue", ["SavedStateHandle", "rememberSaveable"])),
  ("入れるのは小さな値", "入れるのは、IDのような小さな値だけ。大きなデータは、ストレージに置きます。", ("vs", "一覧のデータを丸ごと保存", "ID だけ保存して読み直す")),
  ("まとめ", "ViewModelは回転まで。プロセスの終了には、保存された状態で備えます。", ("list", "gray", ["回転:ViewModel", "プロセス終了:保存された状態", "ずっと残す:ストレージ"])),
 ]),
 dict(slug="robust-05-cancellation-exception", title="キャンセルの例外は握りつぶさない", tags=["コルーチン", "CancellationException", "例外処理"], src=[COR], scenes=[
  ("全部つかまえれば安全?", "例外は、全部つかまえておけば安全。コルーチンでは、そうとは限りません。", ("code", "try { … }\ncatch (e: Exception) { }")),
  ("キャンセルも例外", "コルーチンのキャンセルは、例外を使って伝わります。", ("box", "blue", "CancellationException"), "コルーチンのキャンセルは、例外を使って伝わります。"),
  ("つかまえると止まらない", "これを握りつぶすと、止まるはずのコルーチンが、動き続けます。", ("flow", ["キャンセルの例外", "握りつぶす", "止まらない"], ["gray", "red", "red"])),
  ("具体的な型をつかまえる", "つかまえるのは、通信の失敗など、具体的な型にします。", ("code", "catch (e: IOException) { … }")),
  ("つかまえたら投げ直す", "キャンセルの例外をつかまえたときは、必ず投げ直します。", ("code", "catch (e: CancellationException) {\n  throw e\n}")),
  ("キャンセルは協力で成り立つ", "キャンセルは、処理の側が協力して、初めて止まる仕組みです。", ("box", "gray", "キャンセルは協調的")),
  ("まとめ", "つかまえるのは具体的な例外だけ。キャンセルの例外は、握りつぶしません。", ("vs", "catch (e: Exception)", "catch (e: IOException)", "code")),
 ]),
 dict(slug="robust-06-inject-dispatchers", title="Dispatcherは外から渡す", tags=["コルーチン", "Dispatcher", "テスト"], src=[COR], scenes=[
  ("どのスレッドで動かすか", "Dispatcherは、コルーチンを、どのスレッドで動かすかを決めるものです。", ("box", "blue", "Dispatcher:\nどのスレッドで動かすか")),
  ("直接書きがち", "クラスの中に、直接書いてしまいがちです。", ("code", "withContext(Dispatchers.IO) {\n  …\n}")),
  ("テストで差し替えられない", "直接書くと、テストのときに、差し替えられません。", ("box", "red", "テストで差し替えられない")),
  ("引数で受け取る", "そこで、コンストラクタの引数で受け取ります。", ("code", "class NewsRepository(\n  private val dispatcher:\n    CoroutineDispatcher =\n      Dispatchers.Default\n)")),
  ("テストではテスト用を渡す", "テストでは、テスト用のDispatcherを渡します。本番のコードは、変えずに済みます。", ("vs", "本番:Dispatchers.Default", "テスト:TestDispatcher")),
  ("呼ぶ側は気にしない", "スレッドを切り替える責任は、その処理を持つクラスにあります。呼ぶ側は、気にせず呼べます。", ("box", "gray", "メインスレッドから\n安全に呼べる")),
  ("まとめ", "Dispatcherは、中に書かず、外から渡す。テストしやすく、変更にも強くなります。", ("box", "green", "中に書かず 外から渡す")),
 ]),
 dict(slug="robust-07-lifecycle-aware-collect", title="見えていない画面でデータを集めない", tags=["Flow", "collectAsStateWithLifecycle", "ライフサイクル"], src=[LIFE], scenes=[
  ("画面は裏に回る", "アプリの画面は、裏に回ることがあります。その間も、データを集め続けていませんか。", ("flow", ["画面が見えている", "画面が裏に回る"])),
  ("集め続けると無駄", "見えていない画面のために、通信やデータベースの監視が、動き続けます。", ("box", "red", "見えないのに動き続ける")),
  ("ライフサイクルに合わせる", "そこで、画面の状態に合わせて、集めるのを止めます。", ("vs", "見えている:集める", "見えていない:止める")),
  ("Composeでの書き方", "Composeでは、この関数を使います。", ("code", "val state by viewModel.uiState\n  .collectAsStateWithLifecycle()"), "コンポーズでは、この関数を使います。"),
  ("始まりと終わり", "画面が見え始めたら集め、見えなくなったら止めます。", ("flow", ["STARTED:集め始める", "STOPPED:止める"], ["green", "gray"]), "画面が見え始めたら集め、見えなくなったら止めます。"),
  ("Viewでの書き方", "従来のビューでは、こちらを使います。", ("code", "repeatOnLifecycle(\n  Lifecycle.State.STARTED) {\n  …\n}"), "従来のビューでは、こちらを使います。"),
  ("まとめ", "データを集めるのは、画面が見えている間だけ。電池と通信を、無駄にしません。", ("box", "green", "集めるのは 見えている間だけ")),
 ]),
 dict(slug="robust-08-modules-know-less", title="モジュールは「知らない」ほど強い", tags=["モジュール分割", "マルチモジュール", "設計"], src=[MOD], scenes=[
  ("1か所直すと全部に響く", "1か所直したら、関係ない場所が壊れた。原因は、つながりすぎです。", ("box", "red", "1か所の変更が全体に響く")),
  ("モジュールに分ける", "アプリを、役割ごとのモジュールに分けます。", ("list", "blue", ["data", "feature", "app", "common"])),
  ("目指すのは2つ", "目指すのは、低い結合と、高い凝集です。", ("list", "green", ["低結合", "高凝集"])),
  ("低結合", "低結合は、ほかのモジュールの中身を、知らないこと。", ("box", "gray", "低結合:\n相手の中身を知らない")),
  ("高凝集", "高凝集は、1つのモジュールの役割が、はっきりしていること。", ("box", "gray", "高凝集:\n役割がはっきりしている")),
  ("見せる範囲を絞る", "そのために、外に見せるものを、最小限にします。", ("code", "internal class NewsDao\n\nimplementation(project(\":data\"))")),
  ("まとめ", "相手を知らないほど、変更の影響は広がらない。それが、モジュール分割のねらいです。", ("box", "green", "知らないほど 壊れにくい")),
 ]),
 dict(slug="robust-09-testable-design", title="テストしやすい形は、壊れにくい形", tags=["依存性注入", "Hilt", "テスト"], src=[HILT], scenes=[
  ("テストが書けないクラス", "テストを書こうとしたら、書けない。そのクラスは、依存を自分で作っています。", ("code", "class NewsViewModel {\n  val repo = NewsRepository()\n}")),
  ("差し替えられない", "中で作っていると、テストのときに、偽物に差し替えられません。", ("box", "red", "中で作る = 差し替えられない")),
  ("外から受け取る", "依存は、コンストラクタで、外から受け取ります。", ("code", "class NewsViewModel(\n  private val repo: NewsRepository\n)")),
  ("テストでは偽物を渡す", "すると、テストでは、偽物を渡すだけで済みます。", ("vs", "本番:本物の Repository", "テスト:偽物の Repository")),
  ("単体テストに道具は不要", "公式も、単体テストには、DIの道具は要らないとしています。直接作って渡せば十分です。", ("box", "gray", "単体テスト:\n直接作って渡す")),
  ("UIテストでは差し替える", "画面を通すテストでは、Hiltの仕組みで、依存を差し替えます。", ("code", "@HiltAndroidTest\nclass SettingsTest { … }")),
  ("まとめ", "依存を外から受け取る形は、テストしやすく、部品の入れ替えにも強くなります。", ("box", "green", "依存は外から受け取る")),
 ]),
 dict(slug="robust-10-fakes-over-mocks", title="モックよりフェイク", tags=["テスト", "フェイク", "テストダブル"], src=[TD], scenes=[
  ("本物の代わりを使う", "テストでは、通信やデータベースの代わりに、代役を使います。", ("flow", ["テストしたいクラス", "代役"])),
  ("代役にも種類がある", "代役には、いくつか種類があります。", ("list", "gray", ["フェイク", "モック", "スタブ"])),
  ("フェイク", "フェイクは、本物と同じように動く、簡単な実装です。", ("code", "class FakeNewsRepository\n  : NewsRepository {\n  val items = mutableListOf<News>()\n}")),
  ("公式はフェイクを優先", "公式は、フェイクを優先としています。軽くて、特別な道具が要らないからです。", ("box", "blue", "フェイクを優先")),
  ("なぜ壊れにくいのか", "フェイクは、ふるまいを確かめます。中の呼び出し方が変わっても、テストは壊れません。", ("vs", "どう呼ばれたかを確かめる", "結果がどうなったかを確かめる")),
  ("テストの3つの規模", "テストの規模は3つ。小さいテストほど、速く、数を多くできます。", ("list", "gray", ["small:単体", "medium:結合", "big:端から端まで"])),
  ("まとめ", "代役は、まずフェイクから。ふるまいを確かめるテストは、長持ちします。", ("box", "green", "代役は まずフェイク")),
 ]),
 dict(slug="robust-11-strictmode", title="うっかりを開発中に見つける", tags=["StrictMode", "メインスレッド", "デバッグ"], src=[SM], scenes=[
  ("気づかないうっかり", "メインスレッドで、うっかりファイルを読んでいた。動くので、気づきません。", ("box", "red", "メインスレッドで\nファイルを読んでいた")),
  ("あとで効いてくる", "でも、遅い端末では、画面が固まる原因になります。", ("flow", ["メインスレッドで読み書き", "画面が固まる"], ["gray", "red"])),
  ("StrictMode", "これを、開発中に見つける道具が、StrictModeです。", ("box", "blue", "StrictMode")),
  ("書き方", "アプリの最初に、何を検出するかを設定します。", ("code", "StrictMode.setThreadPolicy(\n  ThreadPolicy.Builder()\n    .detectAll()\n    .build())")),
  ("何を見つけるか", "メインスレッドでの、意図しないディスクや通信へのアクセスを、見つけます。", ("list", "gray", ["ディスクの読み書き", "ネットワーク通信"])),
  ("安全装置ではない", "ただし、セキュリティの仕組みではありません。すべてを検出する保証もありません。", ("vs", "安全を守る仕組み", "開発者のための道具")),
  ("まとめ", "StrictModeは、うっかりを、ユーザーに届く前に見つけるための道具です。", ("box", "green", "届く前に見つける")),
 ]),
 dict(slug="robust-12-vitals-thresholds", title="落ちる割合には基準がある", tags=["Android vitals", "クラッシュ", "ANR"], src=[VIT], scenes=[
  ("どのくらい落ちたら問題?", "アプリが、どのくらい落ちたら問題なのか。基準の数字があります。", ("big", "何%?", "落ちる割合")),
  ("Android vitals", "Android vitalsは、グーグルプレイが集める、アプリの安定性の指標です。", ("box", "blue", "Android vitals")),
  ("中心になる2つ", "中心になるのは2つ。クラッシュの割合と、ANRの割合です。", ("list", "gray", ["クラッシュ発生率", "ANR 発生率"])),
  ("クラッシュの基準", "ユーザーが気づくクラッシュの発生率は、全体で1.09パーセントが、しきい値です。", ("big", "1.09%", "ユーザーが認識するクラッシュ発生率"), "ユーザーが気づくクラッシュの発生率は、全体で、いってんぜろきゅうパーセントが、しきい値です。"),
  ("ANRの基準", "ANRの発生率は、0.47パーセントです。", ("big", "0.47%", "ユーザーが認識する ANR 発生率"), "エーエヌアールの発生率は、れいてんよんななパーセントです。"),
  ("超えるとどうなる", "超えると、ストアで見つけにくくなったり、警告が出たりする可能性があります。", ("list", "red", ["見つけにくくなる可能性", "ストアに警告が出る可能性"])),
  ("まとめ", "安定性には、数字の基準がある。設計の良し悪しは、この数字で確かめられます。", ("box", "green", "安定性は数字で確かめる")),
 ]),
]
