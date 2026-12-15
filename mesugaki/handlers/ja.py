# 本檔案由 solomonjoeykao 於 2026-12 修改（繁體中文／日文雙語化），原作者：Stargazed-Dreamer，依 Apache License 2.0 授權。
'''日本語メスガキ台詞

口調のポイント：一人称「あたし」、相手は「お兄さん／おにーさん」、
「ざぁこ♡」「ざこざこ」「よわよわ」「なっさけな～い」の煽り、
「ぷーくすくす」「きゃはっ」の笑い声、「～じゃん」「～でしょ？」「もしかして～？」の見下し、
「大人のくせに」「～でちゅか～？」の子ども扱い、たまに「べ、別に…」とツンデレが漏れる。

SIMPLE：各例外のデフォルト台詞（解析ルールに当てはまらない時）。{text}、{h} が使える
TEMPLATES：_rules.RULES のルール id に対応。ルールの名前付きグループが使える
'''
from mesugaki.data import LANG_JA as L
from mesugaki.handlers._rules import build

SIMPLE = {
    # 基本例外
    "BaseException": "ぷーくすくす♡ 一番基本の例外もダメなの～？ざぁこ{h} {text}",
    "SystemExit": "え～逃げちゃうの～？おにーさんよわよわ～♡ そう簡単に帰さないんだから～",
    "KeyboardInterrupt": [
        "Ctrl+C押しちゃった～？図星だった？ざぁこ{h}",
        "きゃはっ♡ Ctrl+Cで逃げるとか、おにーさんビビりすぎ～",
    ],
    "GeneratorExit": "ふーん、ジェネレーター閉じちゃったんだ～。じゃあ、あたしも帰ろーっと♡",
    "Exception": [
        "ぷーくすくす♡ こんな基本的なエラー出しちゃうんだ～ざぁこ{h} {text}",
        "え、うそでしょ～？大人のくせにこんなのでコケるの～？ {text}",
    ],
    "BaseExceptionGroup": "うわ～エラーまとめて出すとか、おにーさんエラー製造機～？{h} {text}",
    "ExceptionGroup": [
        "うわ～エラーまとめて出すとか、おにーさんエラー製造機～？{h} {text}",
        "ぷぷっ♡ エラーが団体さんで来てる～ざこのコードってにぎやか～ {text}",
    ],
    "PythonFinalizationError": "ばーか♡ インタプリタもう閉店だよ？今さら何してるの～ {text}",
    # イテレーション
    "StopIteration": "ばーか♡ もう何も残ってないってば！これ以上ねだったら怒るよ～？",
    "StopAsyncIteration": "ざぁこ♡ 非同期イテレーターももう空っぽ～。あげられるものなーんにもないよ～",
    # 算術
    "ArithmeticError": "算数もできないの～？指で数えるとこから教えてあげよっか{h}？ {text}",
    "FloatingPointError": "浮動小数点もまともに扱えないんだ～ざこざこ～♡",
    "OverflowError": "ばーか♡ 数字大きすぎて入りきらないじゃん！加減ってもの知らないの～？",
    "ZeroDivisionError": [
        "ざぁこ♡ ゼロで割っちゃダメって、小学生でも知ってるよ～？",
        "ぷーくすくす♡ ゼロ除算とか、おにーさん算数からやり直したら～？",
    ],
    "AssertionError": "きゃはっ♡ 自分で書いたassertに自分で引っかかってる～理由も書いてないとか、なっさけな～い",
    "AttributeError": "ばーか♡ そんな属性ないってば！ {text}",
    # バッファ・IO
    "BufferError": "ざぁこ♡ バッファひとつ扱えないとか、ほんと使えな～い",
    "EOFError": "ばーか♡ もう最後まで読んじゃったよ～。もう何も出てこないってば～",
    # インポート
    "ImportError": "ぷーくすくす♡ モジュールもインポートできないの～？よわよわ～ {text}",
    "ModuleNotFoundError": "ざぁこ♡ モジュールも見つけられないんだ～ {text}",
    # ルックアップ
    "LookupError": "見つからないんだ～？ざこはやっぱりざこだね{h} {text}",
    "IndexError": "ばーか♡ インデックス範囲外！数も数えられないの～？",
    "KeyError": "は？そんなキーないんですけど～。おにーさん記憶力よわよわ～♡",
    "MemoryError": "ばーか♡ メモリパンパンじゃん！おにーさんのコードって遠慮ってもの知らないよね～",
    "NameError": "ばーか♡ 名前も間違えるとか、ざこざこ～ {text}",
    "UnboundLocalError": "ざぁこ♡ ローカル変数も扱えないんだ～ {text}",
    # OS
    "OSError": "ふーん、システムもまともに扱えないんだ～ざぁこ♡ {text}",
    "BlockingIOError": "ブロックされてるよ～？あたし今動きたくな～い♡",
    "ChildProcessError": "子プロセスの面倒も見れないの～？おにーさんダメダメ～",
    "ConnectionError": "ネットにも繋がらないの～？直してあげないよ～だ♡ {text}",
    "BrokenPipeError": "パイプ壊れちゃった～。もう付き合ってあげな～い♡",
    "ConnectionAbortedError": "接続切られちゃったね～。相手に愛想尽かされたんじゃない？きゃはっ♡",
    "ConnectionRefusedError": "ぷーくすくす♡ 接続拒否されてる～。サーバーにまで相手にされないんだ～",
    "ConnectionResetError": "接続リセットされちゃった～。向こうも我慢の限界だったんじゃない～？",
    "FileExistsError": "ざぁこ♡ ファイルもうあるってば～ {text}",
    "FileNotFoundError": "ばーか♡ ファイルも見つけられないとか、ざこざこ～ {text}",
    "InterruptedError": "も～邪魔しないでよ！集中してたのに～おにーさんのせいだからね！",
    "IsADirectoryError": "ばーか♡ それフォルダだよ？ファイルとフォルダの区別もつかないの～？",
    "NotADirectoryError": "ざぁこ♡ それフォルダじゃないよ～？目、大丈夫～？",
    "PermissionError": "きゃはっ♡ 権限ないよ～？ざこがあたしの物に触ろうなんて百年早いんだから{h}",
    "ProcessLookupError": "ばーか♡ そのプロセスもう存在しないよ～。空気とお話してるの～？",
    "TimeoutError": [
        "ざぁこ♡ タイムアウト～。待ちくたびれて寝ちゃうとこだったよ～",
        "おっそ～い♡ おにーさんのコード、カメさんより遅いんじゃない？ぷぷっ",
    ],
    "ReferenceError": "ばーか♡ そのオブジェクトとっくに回収されてるよ～。まだ未練あるの～？",
    # ランタイム
    "RuntimeError": "ぷーくすくす♡ 実行中にコケちゃった～よわよわ～ {text}",
    "NotImplementedError": "ばーか♡ そこまだ書いてないじゃん！自分で掘った穴忘れちゃったの～？",
    "RecursionError": [
        "ざぁこ♡ 再帰深すぎ！合わせ鏡でもしてるの～？",
        "自分で自分を呼びすぎてパンクとか～おにーさん自分のこと好きすぎでしょ♡",
    ],
    # 構文
    "SyntaxError": "うそでしょ～？構文から間違えてるの？もしかしてPython初日でちゅか～{h}？ {text}",
    "IndentationError": "ざぁこ♡ インデントもそろえられないの～？だらしな～い {text}",
    "TabError": "ばーか♡ タブとスペース混ぜるとか！そういうだらしない人、きら～い",
    "SystemError": "インタプリタまで壊しちゃったの～？ざこのくせにすご～い（棒） {text}",
    # 型・値
    "TypeError": "ぷーくすくす♡ 型まちがえてる～ざぁこ{h} {text}",
    "ValueError": "型は合ってるのに値がダメとか～惜しかったね、ざぁこ{h} {text}",
    # Unicode
    "UnicodeError": "ばーか♡ Unicodeもまともに扱えないの～？ {text}",
    "UnicodeDecodeError": "ばーか♡ Unicodeデコードもできないの～？ {text}",
    "UnicodeEncodeError": "ばーか♡ Unicodeエンコードもできないの～？ {text}",
    "UnicodeTranslateError": "ざぁこ♡ Unicode変換もできないんだ～文字にがてなの～？",
    # 警告
    "Warning": "ちゃんと警告してあげたのに、読めた～？ざこ♡ {text}",
    "DeprecationWarning": "ばーか♡ それとっくに非推奨だよ？おにーさんいつの時代の人～？",
    "PendingDeprecationWarning": "ざぁこ♡ それもうすぐ廃止だよ～。早く替えないと知らないからね～",
    "RuntimeWarning": "きゃはっ♡ 実行時警告～。なんか危ないことしてな～い？ {text}",
    "SyntaxWarning": "ばーか♡ 構文なんか変だよ～見てらんな～い {text}",
    "UserWarning": "ざぁこ♡ あなた宛ての警告だよ～素直に聞いときなよ～ {text}",
    "FutureWarning": "ばーか♡ それ将来変わるよ～？時代に置いてかれちゃうね～",
    "ImportWarning": "ざぁこ♡ インポートのときなんか変だったよ～",
    "UnicodeWarning": "ばーか♡ Unicode警告～。あたしの言葉わかる～？",
    "BytesWarning": "ざぁこ♡ bytesとstrの区別もつかないの～？ぷぷっ",
    "ResourceWarning": "リソース使ったら閉じなよ～。おにーさんの部屋も絶対散らかってるでしょ♡ {text}",
    "EncodingWarning": "ばーか♡ エンコーディング指定しないでファイル開くとか～文字化けしても泣かないでよね～",
    # 標準ライブラリ／サードパーティ
    "JSONDecodeError": "ぷーくすくす♡ これのどこがJSONなの～？宇宙語？ {text}",
    "CalledProcessError": "ざぁこ♡ 外部コマンド失敗しちゃった～ {text}",
    "TimeoutExpired": "おっそ～い♡ 外部コマンドがタイムアウトしちゃった～ {text}",
    "HTTPError": "ぷーくすくす♡ HTTPリクエスト失敗～ {text}",
    "URLError": "ばーか♡ URLに繋がらないよ～？打ち間違い？それともネットないの～？ {text}",
    "CancelledError": "ふーん、キャンセルされちゃったんだ～。おにーさんのタスク、誰もいらないって～",
    "InvalidOperation": "ばーか♡ Decimalはそうやって使うんじゃないの！あたし精密なんだから～",
    "PatternError": "ぷーくすくす♡ そんな正規表現、あたしでも読めな～い {text}",
    "BadZipFile": "ざぁこ♡ それzipじゃないじゃん！拡張子でごまかせると思った～？",
    "UnpicklingError": "ばーか♡ そのpickle壊れてるよ～食べられな～い",
    "PicklingError": "ざぁこ♡ それはpickleできないよ～なんでも瓶詰めにできると思わないでよね～",
    "gaierror": "ぷーくすくす♡ ドメイン名も引けないの～？URL間違い？ネットない？ {text}",
    "SSLError": "ばーか♡ SSL証明書がおかしいよ！知らないサーバーとはお話ししないんだから～",
}

TEMPLATES = {
    # AttributeError
    "attr_none": [
        'ばーか♡ それ None だよ？None に "{attr}" なんてあるわけないじゃん。return 書き忘れた～？',
        'ぷーくすくす♡ None に "{attr}" ちょうだいって？空気は返事しないよ～ざぁこ♡',
    ],
    "attr_module": 'ざぁこ♡ モジュール "{module}" に "{attr}" なんてないよ～？スペルミス？それともバージョン古いの～？',
    "attr_class": 'ばーか♡ クラス "{type}" 自体に "{attr}" なんて属性ないってば！',
    "attr_readonly": 'きゃはっ♡ "{type}" の "{attr}" は読み取り専用だよ～ざこが勝手にいじらないで！',
    "attr_nosetter": 'ばーか♡ "{type}" の "{attr}" には setter がないの。見るだけで我慢しなよ～',
    "attr_obj": 'ばーか♡ "{type}" オブジェクトに "{attr}" なんて属性ないってば！信じないなら本人に聞いてみたら～？(ー`´ー)',
    # NameError / UnboundLocalError
    "name": 'ざぁこ♡ "{name}" なんて子、知らないよ～？ちゃんと定義した～？',
    "name_free": 'ばーか♡ 外側の "{name}" にまだ値入ってないのに、内側で使おうとしたの？順番逆だよ～',
    "unbound": 'ばーか♡ "{name}" にまだ値入れてないのに使おうとしたの～？せっかちすぎ～（global／nonlocal 忘れてない？）',
    # Import
    "import_circular": 'ぷーくすくす♡ "{module}" と "{name}" がお互いに import してぐるぐる～循環インポートとか、自分のしっぽ追いかけてるの～？',
    "import_name": 'ざぁこ♡ "{module}" に "{name}" なんてないよ～？スペルミスじゃない～？',
    "import_relative": "ばーか♡ 相対インポートはパッケージの中じゃないと使えないの！直接実行したらダメに決まってるじゃん～",
    "module": 'ぷーくすくす♡ "{module}" なんてモジュールないよ～？自分で pip install しなよ、ざぁこ♡',
    # ルックアップ
    "key": "は？{key}？そんなキーないんですけど～。おにーさん記憶力よわよわ～♡",
    "index_pop_empty": "ばーか♡ {type} もう空っぽなのに pop するの？なーんにも残ってないってば～",
    "index_pop": "ざぁこ♡ pop の位置が範囲外だよ～",
    "index_range": [
        "ばーか♡ {type} のインデックス範囲外！数も数えられないの～？",
        "え～その {type} そんなに長くないよ？何番目取ろうとしたの～？ぷぷっ",
    ],
    # TypeError
    "type_too_many": "ばーか♡ {func} は {expected} 個しか受け取らないのに {given} 個も押し付けたの？（メソッドなら self 忘れてない～？）",
    "type_range": "ばーか♡ {func} は {min}～{max} 個しか受け取らないのに {given} 個も渡したの？数も数えられないの～？",
    "type_missing": "ざぁこ♡ {func} に引数があと {count} 個足りないよ：{args}～ ちゃんと全部渡しなよ、気が利かないな～",
    "type_unexpected_kw": 'ぷーくすくす♡ {func} に "{arg}" なんて引数ないよ～？勝手に名前つけちゃったの～？',
    "type_multiple": 'ばーか♡ "{arg}" を2回も渡してるよ！{func} が混乱しちゃってるじゃん～',
    "type_no_args": "ざぁこ♡ {func} は引数なんて受け取らないの。押し付けないでよ～",
    "type_concat": "ぷーくすくす♡ {left} と {right} は + でくっつかないよ～先に str() とかで変換しなきゃ、ざぁこ♡",
    "type_operand": 'ばーか♡ "{left}" と "{right}" に {op} は使えないってば！りんご＋バナナは何になるの～？',
    "type_unary": 'ざぁこ♡ "{type}" に単項演算子 {op} は使えないよ～',
    "type_compare": 'ぷーくすくす♡ "{left}" と "{right}" を {op} でどうやって比べるの？身長？体重～？',
    "type_not_callable": [
        'ばーか♡ "{type}" は関数じゃないよ？呼んでどうするの。カンマ忘れ？それとも変数名で関数を上書きしちゃった～？',
        'ぷーくすくす♡ "{type}" にカッコつけて呼んでも、返事なんてしてくれないよ～',
    ],
    "type_not_subscriptable": 'ざぁこ♡ "{type}" に [] は使えないよ！（None なら、関数で return 忘れてない～？）',
    "type_not_iterable": 'ばーか♡ "{type}" はループできないってば！ひとつしかないのに一個ずつ取り出せるわけないじゃん～',
    "type_no_len": 'ぷーくすくす♡ "{type}" に長さなんてないよ～何を測りたいの～？',
    "type_unhashable": 'ばーか♡ "{type}" はミュータブルだから dict のキーや set には入れられないの！tuple にしてみたら～？',
    "type_item_assign": 'きゃはっ♡ "{type}" はイミュータブルだよ～書き換えようなんて、ざこの夢だね～',
    "type_item_delete": 'ばーか♡ "{type}" の中身は消せないってば～',
    "type_not_int": 'ざぁこ♡ "{type}" は整数として使えないよ！int() してからにしなよ～',
    "type_indices": 'ばーか♡ {type} のインデックスは整数だってば。"{got}" 渡してどうするの～？',
    "type_seq_mul": 'ぷーくすくす♡ シーケンスは整数でしか掛けられないの。"{type}" で掛けて0.5個コピーするつもり～？',
    "type_abstract": "ばーか♡ {cls} は抽象クラスだよ！抽象メソッドも実装してないのにインスタンス作ろうとしたの～？",
    "type_format": 'ざぁこ♡ "{type}" はその書式指定に対応してないよ～（None じゃない？）',
    "type_join": 'ばーか♡ join は文字列しか食べないの！{index} 番目が "{got}" だよ、先に str にしなよ～',
    "type_arg_must": 'ぷーくすくす♡ {func} が欲しいのは {expected} なのに "{got}" 渡してる～ざぁこ♡',
    # ValueError
    "val_int": "ばーか♡ {value} のどこが {base} 進数の整数なの？目、大丈夫～？",
    "val_float": "ざぁこ♡ {value} は数字じゃないよ～浮動小数点に変換？夢見すぎ～",
    "val_unpack_many": "ぷーくすくす♡ 値多すぎ！受け取る変数 {expected} 個しかないのに、入りきらないよ～",
    "val_unpack_few": "ばーか♡ {expected} 個欲しいのに {got} 個しかないじゃん、足りないよ～",
    "val_math": "ざぁこ♡ それ数学的に無理だよ！負の数のルートとか log(0) とか、中学数学からやり直し～",
    "val_not_in_list": "ぷーくすくす♡ そんなものリストに入ってないよ～ないのに消したり探したりするの～？",
    "val_substring": "ばーか♡ その部分文字列、どこにもないよ～（見つからない時に -1 が欲しいなら find 使いなよ）",
    "val_empty": "ざぁこ♡ 空っぽのものに {func}() とか～空っぽから何を選ぶの～？",
    "val_strptime": "ばーか♡ {value} とフォーマット {fmt} が全然合ってないじゃん！日付もまともに書けないの～？",
    "val_closed_file": "ぷーくすくす♡ ファイルもう閉じてるのに読み書きするの？金魚並みの記憶力～",
    "val_int_base": "ばーか♡ 基数は 2～36（か 0）だけだよ～",
    # 算術
    "overflow_float": "ばーか♡ 数字大きすぎて float に入りきらないよ！宇宙の原子の数でも数えてるの～？",
    # ファイルシステム
    "path_not_found": [
        'ぷーくすくす♡ "{path}"？そんなファイルないよ～。パスも打てないの、ざぁこ♡',
        'ばーか♡ "{path}" なんて存在しないよ！作業ディレクトリ、思ってる場所と違うんじゃない～？',
    ],
    "path_exists": 'ばーか♡ "{path}" もうあるよ～？自分で作ったの忘れちゃった～？',
    "path_permission": 'きゃはっ♡ "{path}" の権限ないよ～？ざこがあたしの物に触ろうなんて百年早いんだから～',
    "path_is_dir": 'ばーか♡ "{path}" はフォルダだよ？ファイルとフォルダの区別もつかないの～？',
    "path_not_dir": 'ざぁこ♡ "{path}" はフォルダじゃないよ～？目、大丈夫～？',
    # Unicode
    "decode": 'ざぁこ♡ "{codec}" じゃ {pos} 番目の {byte} が読めないってさ～エンコーディング間違えてるでしょ？（encoding="utf-8" や "cp932" を試してみたら？）',
    "encode": 'ざぁこ♡ "{codec}" は {pos} 番目の "{char}" がお気に召さないみたい～ {reason}',
    # SyntaxError
    "syn_never_closed": "ばーか♡ '{char}' 開けっぱなし！始めたことは最後までやりなよ～",
    "syn_unmatched": "ぷーくすくす♡ '{char}' が余ってるよ～相方どこ行ったの？おにーさんと同じでひとりぼっちだね～",
    "syn_mismatch": "ばーか♡ '{open}' で始めて '{close}' で閉じるとか、カッコのペアも作れないの～？",
    "syn_unterminated": "ざぁこ♡ 文字列のクォート閉じてないよ！開けっぱなしで何入れるつもり～？",
    "syn_colon": "ばーか♡ ここコロン ':' 抜けてるよ！if とか for とか def の後には必要なの、覚えなよ～",
    "syn_print": "ぷーくすくす♡ print にはカッコいるよ～おにーさんまだ Python 2 の時代に生きてるの～？",
    "syn_comma": "ざぁこ♡ カンマ忘れてない～？全部くっついちゃってるよ～",
    "syn_eq": "ばーか♡ 比較は == だよ、= じゃないの！イコール1個は代入だってば～",
    "syn_outside_func": "ぷーくすくす♡ {kw} は関数の中でしか使えないよ～外にポイ捨てしちゃダメ～",
    "syn_outside_loop": "ばーか♡ {kw} はループの中でしか使えないの！外で何から抜けるつもり～？",
    "syn_invalid_char": "ざぁこ♡ '{char}'（U+{code}）はコードに書いちゃダメな文字だよ！日本語入力のまま全角で打ったでしょ～？",
    "syn_decimal": "ばーか♡ 数字の後に文字？変数名は数字から始められないってば～",
    "syn_fstring": "ぷーくすくす♡ f-string 壊れてるよ～ {detail}",
    "syn_eof": "ざぁこ♡ コード途中で終わってるよ？カッコ閉じ忘れてない～？",
    "ind_expected_after": "ばーか♡ {line} 行目の {what} の後はインデントしなきゃダメでしょ！コロンの後スカスカだよ～",
    "ind_expected": "ばーか♡ コロンの後はインデントしなきゃダメでしょ！スカスカだよ～",
    "ind_unexpected": "ざぁこ♡ いきなりインデント増やしてどうしたの？ここはいらないよ～",
    "ind_unindent": "ぷーくすくす♡ インデントがどの段にも合ってないよ～タブとスペース混ざってない～？",
    # 断言
    "assert_msg": "きゃはっ♡ 自分で書いたassertに自分で引っかかってる～なっさけな～い「{msg}」",
    # 標準ライブラリ／サードパーティ
    "json": "ぷーくすくす♡ JSON の {line} 行目 {col} 列目が壊れてるよ～（{msg}）カンマ多すぎ？シングルクォート使った？",
    "subprocess": "ざぁこ♡ コマンド {cmd} 失敗、終了コード {code}～外部プログラムも言うこと聞いてくれないんだ～",
    "subprocess_timeout": "おっそ～い♡ コマンド {cmd} が {sec} 秒経っても終わらないよ～もう待ってあげな～い",
    "http_404": "ぷーくすくす♡ 404 Not Found～URL間違えてるでしょ、ざぁこ♡ {text}",
    "http_auth": "きゃはっ♡ 権限ないよ（401/403）～ざこは門前払い～ {text}",
    "http_5xx": "ふん、サーバーが勝手に壊れてるだけ（5xx）だし、今回は笑わないであげる…べ、別に同情してるわけじゃないんだからね！ {text}",
    "http": "ばーか♡ HTTP {code} エラーだよ～ {text}",
}

SUGGESTIONS = {
    "suggest": "（'{name}' って打ちたかったんでしょ？ばーか♡）",
    "suggest_import": "（import {name} 忘れてない～？ざぁこ♡）",
}

build(L, SIMPLE, TEMPLATES, SUGGESTIONS)
