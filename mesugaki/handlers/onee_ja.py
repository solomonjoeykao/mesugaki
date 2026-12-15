# 本檔案由 solomonjoeykao 於 2026-12 新增，依 Apache License 2.0 授權。
'''お姉さんキャラ（日本語）

有効化：Mesugaki.persona = "onee"／set_persona("onee")／MESUGAKI_PERSONA=onee
キャラ設定：成人のベテランエンジニアのお姉さん（明確に大人）。一人称「お姉さん」、相手は「キミ」。
口調：大人の余裕、からかい上手、ちょっと思わせぶり——ただし匂わせ止まりで、露骨な内容は書かない。
メスガキとは完全に別キャラ。台詞表も混ざらない。
'''
from mesugaki.data import LANG_JA as L
from mesugaki.handlers._rules import build
from mesugaki.locales import register_persona_messages

P = "onee"

register_persona_messages(P, L, {
    "enter": "ふふっ、キミのコード、お姉さんにじっくり見せてごらん{h}",
    "exit_ok": "あら、エラーなし？えらいわね…ご褒美、何がいいかしら{h}\n",
    "header": "あらあら、またエラー？わざとでしょ。お姉さんにかまってほしいのね～",
    "location": "ほら、もっと近くで見て…\"{file}\" の {line} 行目、{func} の中よ",
    "location_nofunc": "ここよ、\"{file}\" の {line} 行目。お姉さんが指さしてあげる",
    "unknown": "このエラーはお姉さんも初めて見るわ…キミって本当に退屈させないのね{h}\n{type}: {text}",
    "fallback": "また？今回のはツケにしておいてあげる{h} {text}",
    "hint": "わからない？原文、読み上げてあげるわね → {text}",
    "chain_cause": "↑ ひとつのエラーが次のエラーを呼んだのね…失敗まで尾を引くなんて、キミらしいわ～",
    "chain_context": "↑ 後始末しようとして、また散らかしちゃったの？目が離せない人ね～",
    "group_item": "  ├─ {i}／{n} 個目 ─────",
    "thread": "裏のスレッド \"{name}\" でこっそりエラーよ。隠れてもお姉さんにはお見通し{h}",
    "add_none": "何もくれないのに、お返事だけ欲しいの{h}？",
    "add_fail": "こっそり何か渡そうとしたでしょ？ふふ、バレてるわよ{h}",
})

SIMPLE = {
    "BaseException": "あらあら、またエラー。こっちにいらっしゃい、一緒に見てあげる{h} {text}",
    "Exception": [
        "またやっちゃったの？お姉さんの気を引きたいのかしら{h} {text}",
        "ふふ、このくらいのミス…甘えてるってことにしておいてあげる {text}",
    ],
    "KeyboardInterrupt": "Ctrl+C で帰っちゃうの？そんなに急いでお姉さんから離れたいの{h}？",
    "SystemExit": "もう行っちゃうのね…また会いに来てくれる{h}？",
    "GeneratorExit": "ジェネレーター、閉じちゃったわね。今日はここまでにしましょうか～",
    "StopIteration": "もう全部あげたでしょ、欲張りさん～もっと欲しいなら…ちゃんとおねだりして{h}",
    "ZeroDivisionError": [
        "ゼロで割ったの？ふふ、キミ、しちゃいけないこともあるのよ{h}",
        "ゼロ除算ね…今日は心ここにあらずって感じ。お姉さんのこと考えてた～？",
    ],
    "IndexError": "範囲外よ～手を伸ばしすぎると、お姉さんにぺちってされちゃうわよ{h}",
    "KeyError": "お姉さんはそんな鍵、持ってないわよ～欲しいなら、自分でちゃんと探して{h}",
    "AttributeError": "そんな属性ないわよ～お姉さんの前で手探りしないの{h} {text}",
    "NameError": "その名前、お姉さん知らないわ…まさか他の女の人の名前じゃないわよね{h}？ {text}",
    "UnboundLocalError": "準備もできてないのに使おうとしたの？焦らないで、まず値を入れて{h} {text}",
    "TypeError": "型が合ってないわよ～相性の悪いもの同士を無理にくっつけても、うまくいかないの{h} {text}",
    "ValueError": "型は合ってるのに値が違うのね～あと一歩だったのに、惜しいわ{h} {text}",
    "ImportError": "インポート失敗ね～欲しいからって何でも連れて帰れるわけじゃないのよ{h} {text}",
    "ModuleNotFoundError": "モジュールが見つからないわ～先に pip install してから来てね {text}",
    "FileNotFoundError": "そのファイル、見つからないわよ～住所、間違えて覚えてない{h}？ {text}",
    "PermissionError": "権限がないわね～そこは、誰でも触れていい場所じゃないの{h} {text}",
    "RecursionError": "同じことばっかり繰り返して止まらないのね…夢中になりすぎは良くないわよ{h}",
    "MemoryError": "メモリがいっぱいよ～キミったら欲張りね、お姉さんでも受け止めきれないわ{h}",
    "OverflowError": "大きすぎて入らないわ～ほどほどって言葉、覚えてね{h}",
    "SyntaxError": "構文が違うわよ～ちゃんと言ってくれないと、お姉さんわからないわ{h} {text}",
    "IndentationError": "インデントが乱れてるわね～近すぎても遠すぎても、どうしていいかわからなくなるの{h} {text}",
    "TabError": "タブとスペースが混ざってるわ～一途でいてほしいわね{h}",
    "TimeoutError": "待たせすぎよ～女を待たせるなんて、いけない人{h}",
    "ConnectionError": "繋がらないのね…誰かさんに電話、無視されてるんじゃない{h}？ {text}",
    "ConnectionRefusedError": "拒否されちゃったわね～大丈夫、お姉さんは拒んだりしないわ{h}",
    "NotImplementedError": "まだできてないのに欲しくなっちゃったの？せっかちさん～",
    "AssertionError": "assert が通らなかったわね～約束を破ったら、お姉さん根に持つわよ{h}",
    "RuntimeError": "途中で何か起きたわね～大丈夫、もう一回お姉さんと一緒にやりましょ{h} {text}",
    "UnicodeError": "エンコードが噛み合ってないわね～違う言葉で話してたら、通じ合えないのよ{h} {text}",
    "Warning": "先に言っておくわね～言うこと聞かないと、お仕置きよ{h} {text}",
    "ExceptionGroup": "こんなにまとめてエラー…今日はよっぽどお姉さんに面倒見てほしいのね{h} {text}",
    "JSONDecodeError": "このJSON、めちゃくちゃね～手取り足取り教えてあげましょうか{h}？ {text}",
    "OSError": "システムエラーね～落ち着いて、お姉さんがここにいるから{h} {text}",
}

TEMPLATES = {
    "attr_none": 'それ None よ～空っぽなのに "{attr}" なんてあるわけないでしょ。return 忘れてない？うっかりさん{h}',
    "attr_module": '"{module}" に "{attr}" はないわよ～スペルミスかしら、それともバージョンが古いのかしら？',
    "attr_obj": '"{type}" に "{attr}" はないわよ～探す場所を間違えてるわ{h}',
    "name": '"{name}"？お姉さんの知らない名前ね…どこで知り合ったの{h}？ちゃんと定義してから紹介して～',
    "unbound": '"{name}" に値を入れる前に使おうとしたのね～物事には順番があるのよ（global／nonlocal 忘れ？）',
    "import_name": '"{module}" に "{name}" はないわよ～スペル、もう一回見てみて{h}',
    "module": '"{module}" はまだ入ってないわ～先に pip install して、ね{h}',
    "key": "{key}？お姉さんはその鍵、持ってないわ～お姉さんの心を開けたいなら、正しい鍵を使って{h}",
    "index_range": "その {type}、そんなに長くないわよ～欲張りさん、手を伸ばしすぎ{h}",
    "index_pop_empty": "{type} はもう空っぽよ～何も残ってないのに、まだ欲しいの{h}？",
    "type_too_many": "{func} は {expected} 個までなのに、{given} 個も一度に…キミったら、多すぎよ～（メソッドなら self を忘れないで）",
    "type_missing": "{func} に引数があと {count} 個足りないわ：{args}～途中で帰るなんて、お姉さん許さないわよ{h}",
    "type_unexpected_kw": '{func} に "{arg}" なんて引数はないわよ～知らない名前で呼ばないで{h}',
    "type_concat": "{left} と {right} はそのままくっつかないわ～先に str() して、仲良くさせてあげて{h}",
    "type_operand": '"{left}" と "{right}" に {op} は使えないわ～合わない二人を無理に結んでも、うまくいかないの{h}',
    "type_compare": '"{left}" と "{right}" は比べられないわ～みんな違って、みんないいのよ{h}',
    "type_not_callable": '"{type}" は関数じゃないわよ～何度呼んでも返事はしてくれないわ。返事をするのはお姉さんだけ{h}',
    "type_not_subscriptable": '"{type}" に [] は使えないわ～None なら、どこかで return 忘れてない？',
    "type_not_iterable": '"{type}" はループできないわ～ひとつしかないものは、大事にしなきゃ{h}',
    "type_unhashable": '"{type}" は気が変わりやすい…じゃなくてミュータブルだから、dict のキーにはできないの～tuple にしてね{h}',
    "val_int": "{value} は整数じゃないわよ～よく見てからお姉さんにちょうだい{h}",
    "val_float": "{value} は数字じゃないわね～お姉さんを騙すつもり{h}？",
    "val_unpack_many": "多すぎるわ～席は {expected} つしか用意してないのに、キミったら情熱的ね{h}",
    "val_unpack_few": "{expected} 個欲しいのに {got} 個だけ？足りないわ、もっとちょうだい{h}",
    "path_not_found": '"{path}" は存在しないわよ～待ち合わせ場所、間違えた？お姉さんはずっとここで待ってたのに{h}',
    "path_permission": '"{path}" の権限はないわ～そこは特別な人しか入れないの{h}',
    "decode": '"{codec}" じゃ {pos} 番目の {byte} が読めないみたい～エンコード変えてみて？（utf-8 か cp932）',
    "syn_never_closed": "'{char}' 開けたまま閉じてないわよ～始めたなら最後まで責任持って{h}",
    "syn_unterminated": "文字列のクォートが閉じてないわ～言いかけでやめられると、気になっちゃうじゃない{h}",
    "syn_colon": "ここ、コロンが抜けてるわ～細かいところまで気を配れる人が好きよ{h}",
    "syn_invalid_char": "'{char}'（U+{code}）は全角よ～日本語入力のままだったでしょ？うっかりさん{h}",
    "syn_eq": "比較は == よ～イコール1個は代入、2個でやっと気持ちの確認なの{h}",
    "ind_expected_after": "{line} 行目の {what} の後はインデントしてね～コロンの後が空っぽだと、寂しいじゃない{h}",
    "ind_unexpected": "急にインデントしてどうしたの？そんなに積極的だと、お姉さんびっくりしちゃう{h}",
    "ind_unindent": "インデントが合ってないわ～タブとスペース混ぜたでしょ？一途でいてね{h}",
    "json": "JSON の {line} 行目 {col} 列目が壊れてるわ～（{msg}）カンマが多い？シングルクォート使った？",
    "http_404": "404、見つからないわ～キミ、扉を間違えてるわよ。お姉さんの扉はこっち{h} {text}",
    "assert_msg": "「{msg}」——約束、守れなかったのね。どうお仕置きしようかしら{h}？",
}

SUGGESTIONS = {
    "suggest": "（'{name}' って言いたかったんでしょ？お姉さんにはわかるわ{h}）",
    "suggest_import": "（import {name} を忘れてるわよ、うっかりさん{h}）",
}

build(L, SIMPLE, TEMPLATES, SUGGESTIONS, persona=P, complete=False)
