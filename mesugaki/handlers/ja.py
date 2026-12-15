# 本檔案由 solomonjoeykao 於 2026-12 修改（繁體中文／日文雙語化），原作者：Stargazed-Dreamer，依 Apache License 2.0 授權。
'''日本語メスガキ台詞

口調のポイント：一人称「あたし」、相手は「お兄さん／おにーさん」、
「ざぁこ♡」「ざこざこ」「よわよわ」「なっさけな～い」の煽り、
「ぷーくすくす」「きゃはっ」の笑い声、「～じゃん」「～でしょ？」「もしかして～？」の見下し、
「大人のくせに」「～でちゅか～？」の子ども扱い、たまに「べ、別に…」とツンデレが漏れる。
'''
from mesugaki.data import register_exception, register_messages, heart, LANG_JA as L
from mesugaki.handlers import _parse

register_messages({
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
    "AssertionError": "きゃはっ♡ 自分で書いたassertに自分で引っかかってる～なっさけな～い {text}",
    # バッファ・IO
    "BufferError": "ざぁこ♡ バッファひとつ扱えないとか、ほんと使えな～い",
    "EOFError": "ばーか♡ もう最後まで読んじゃったよ～。もう何も出てこないってば～",
    # インポート
    "ImportError": "ぷーくすくす♡ モジュールもインポートできないの～？よわよわ～ {text}",
    # ルックアップ
    "LookupError": "見つからないんだ～？ざこはやっぱりざこだね{h} {text}",
    "IndexError": [
        "ばーか♡ インデックス範囲外！数も数えられないの～？",
        "え～そのリストそんなに長くないよ？何番目取ろうとしたの～？ぷぷっ",
    ],
    "MemoryError": "ばーか♡ メモリパンパンじゃん！おにーさんのコードって遠慮ってもの知らないよね～",
    # OS
    "OSError": "ふーん、システムもまともに扱えないんだ～ざぁこ♡ {text}",
    "BlockingIOError": "ブロックされてるよ～？あたし今動きたくな～い♡",
    "ChildProcessError": "子プロセスの面倒も見れないの～？おにーさんダメダメ～",
    "ConnectionError": "ネットにも繋がらないの～？直してあげないよ～だ♡ {text}",
    "BrokenPipeError": "パイプ壊れちゃった～。もう付き合ってあげな～い♡",
    "ConnectionAbortedError": "接続切られちゃったね～。相手に愛想尽かされたんじゃない？きゃはっ♡",
    "ConnectionRefusedError": "ぷーくすくす♡ 接続拒否されてる～。サーバーにまで相手にされないんだ～",
    "ConnectionResetError": "接続リセットされちゃった～。向こうも我慢の限界だったんじゃない～？",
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
    "IndentationError": "ざぁこ♡ インデントもそろえられないの～？だらしな～い",
    "TabError": "ばーか♡ タブとスペース混ぜるとか！そういうだらしない人、きら～い",
    "SystemError": "インタプリタまで壊しちゃったの～？ざこのくせにすご～い（棒） {text}",
    # 値
    "ValueError": "型は合ってるのに値がダメとか～惜しかったね、ざぁこ{h} {text}",
    # Unicode
    "UnicodeError": "ばーか♡ Unicodeもまともに扱えないの～？ {text}",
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
}, lang=L)

@register_exception("AttributeError", lang=L)
def handle_attribute_error(text):
    if result := _parse.attribute(text):
        obj_type, attr = result
        return f'ばーか♡ "{obj_type}" オブジェクトに "{attr}" なんて属性ないってば！信じないなら本人に聞いてみたら～？(ー`´ー)'
    return None

@register_exception("ModuleNotFoundError", lang=L)
def handle_module_not_found_error(text):
    if module := _parse.module(text):
        return f'ぷーくすくす♡ "{module}" なんてモジュールないよ～？自分で pip install しなよ、ざぁこ♡'
    return "ざぁこ♡ モジュールも見つけられないんだ～"

@register_exception("KeyError", lang=L)
def handle_key_error(text):
    key = _parse.key(text) or "それ"
    return f"は？{key}？そんなキーないんですけど～。おにーさん記憶力よわよわ～♡"

@register_exception("NameError", lang=L)
def handle_name_error(text):
    if name := _parse.name(text):
        return f'ざぁこ♡ "{name}" なんて子、知らないよ～？ちゃんと定義した～？'
    return "ばーか♡ 名前も間違えるとか、ざこざこ～"

@register_exception("UnboundLocalError", lang=L)
def handle_unbound_local_error(text):
    if var := _parse.unbound(text):
        return f'ばーか♡ "{var}" にまだ値入れてないのに使おうとしたの～？せっかちすぎ～'
    return "ざぁこ♡ ローカル変数も扱えないんだ～"

@register_exception("FileExistsError", lang=L)
def handle_file_exists_error(text):
    if path := _parse.path(text):
        return f'ばーか♡ "{path}" もうあるよ～？自分で作ったの忘れちゃった～？'
    return "ざぁこ♡ ファイルもうあるってば～"

@register_exception("FileNotFoundError", lang=L)
def handle_file_not_found_error(text):
    if path := _parse.path(text):
        return f'ぷーくすくす♡ "{path}"？そんなファイルないよ～。パスも打てないの、ざぁこ♡'
    return "ばーか♡ ファイルも見つけられないとか、ざこざこ～"

@register_exception("TypeError", lang=L)
def handle_type_error(text):
    if result := _parse.too_many_args(text):
        name, expected, given = result
        return f'ばーか♡ {name} は {expected} 個しか受け取らないのに {given} 個も押し付けたの？数も数えられないの～？'
    if result := _parse.missing_args(text):
        name, count, args = result
        s_args = "、".join(f'"{arg}"' for arg in args)
        return f'ざぁこ♡ {name} に引数があと {count} 個足りないよ：{s_args}～ ちゃんと全部渡しなよ、気が利かないな～'
    return f"ぷーくすくす♡ 型まちがえてる～ざぁこ{heart()} {text}"

@register_exception("UnicodeDecodeError", lang=L)
def handle_unicode_decode_error(text):
    if result := _parse.unicode_decode(text):
        codec, byte, pos, reason = result
        return f'ざぁこ♡ "{codec}" じゃ {pos} 番目の {byte} が読めないってさ～エンコーディング間違えてるでしょ？ {reason}'
    return "ばーか♡ Unicodeデコードもできないの～？"

@register_exception("UnicodeEncodeError", lang=L)
def handle_unicode_encode_error(text):
    if result := _parse.unicode_encode(text):
        codec, char, pos, reason = result
        return f'ざぁこ♡ "{codec}" は {pos} 番目の "{char}" がお気に召さないみたい～ {reason}'
    return "ばーか♡ Unicodeエンコードもできないの～？"
