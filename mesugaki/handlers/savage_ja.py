# 本檔案由 solomonjoeykao 於 2026-12 新增，依 Apache License 2.0 授權。
'''メスガキ・毒舌モード（日本語）

有効化：Mesugaki.savage = True／set_savage(True)／MESUGAKI_SAVAGE=1
口調：同じメスガキだけど容赦なし——「クソザコ」「ゴミコード」「転職したら？」。
線引き：コードの出来だけを罵る。性的な内容・属性や外見いじり・「死ね」系は書かない。
書いていないルールは、その例外（または BaseException）の汎用毒舌台詞＋元メッセージになる。
'''
from mesugaki.data import LANG_JA as L
from mesugaki.handlers._rules import build
from mesugaki.locales import register_persona_messages

P = "mesugaki_savage"

register_persona_messages(P, L, {
    "enter": "はぁ…またキミ？今日はどんなゴミ書いてきたの～？",
    "exit_ok": "…動いた？たまたまでしょ、調子乗んないでよクソザコ{h}\n",
    "header": "あっはははは！また爆発してる～！おにーさんのコード、足で書いてるの～？",
    "location": "\"{file}\" の {line} 行目、{func} の中が腐ってるよ。自分で見に行けば？",
    "location_nofunc": "\"{file}\" の {line} 行目。読み上げるのも恥ずかしいレベル～",
    "unknown": "何このエラー？あたしも見たことないんだけど。ゴミ生成の才能だけはあるね～\n{type}: {text}",
    "fallback": "クソザコ～こんなエラー出せるの逆にすごいよ{h} {text}",
    "hint": "読めないの？だよね～。原文あげるから自分でググりなよ → {text}",
    "chain_cause": "↑ エラーひとつじゃ足りなくて道連れまで作ったの？やらかしの天才～",
    "chain_context": "↑ エラー処理のコードまで壊れてるとか、後始末もできないんだ、ゴミ～",
    "thread": "裏のスレッド \"{name}\" も死んでるよ。まともに動くもの一個でもあるの～？",
})

SIMPLE = {
    "BaseException": "クソザコ～またエラー？罵るのも疲れてきたんだけど{h} {text}",
    "Exception": [
        "あっはは♡ こんなエラー出せるとか、おにーさんのコードってゴミ捨て場？{h} {text}",
        "はぁ、またそれ？転職考えたほうがいいんじゃな～い？ {text}",
    ],
    "KeyboardInterrupt": "Ctrl+Cで逃げた～。逃げるのだけは得意だよね、クソザコ～",
    "SystemExit": "自分で終了したの？今日イチ正しい判断じゃん～",
    "ZeroDivisionError": [
        "ゼロ除算？小学校卒業してる？笑いすぎてお腹痛いんだけど～",
        "クソザコ～ゼロで割れないことも知らないとか、PCが恥ずかしがってるよ",
    ],
    "IndexError": "インデックス範囲外。数も数えられないでよく今まで生きてこれたね～",
    "KeyError": "そんなキーないってばゴミ～自分で何入れたかも覚えてないの？",
    "AttributeError": "そんな属性ないよ。空気相手にプログラミングしてるの？ {text}",
    "NameError": "自分でつけた名前も覚えてないとか、金魚以下～ {text}",
    "UnboundLocalError": "値も入れずに使うとか、キミの頭と同じで空っぽなの？ {text}",
    "TypeError": "型もわかってないの？「型」って何か調べてから出直してきなよ～ {text}",
    "ValueError": "値が違うよ。どこが違うか言うのもめんどい、自分で読んで → {text}",
    "ImportError": "import すら失敗するとか、環境も人生もぐちゃぐちゃでしょ～ {text}",
    "ModuleNotFoundError": "入れてもないモジュール使おうとしたの？pip install も打てないのゴミ～ {text}",
    "FileNotFoundError": "ファイルなんてないよ。パスも打てないのにプログラミングとか～ {text}",
    "PermissionError": "権限ないのに触ろうとして拒否されてる～当然でしょ {text}",
    "RecursionError": "無限再帰でパンク。コードも思考もずっと同じとこぐるぐるしてるね～",
    "MemoryError": "メモリ食い尽くした～ゴミコードはゴミを生むのも上手だね～",
    "SyntaxError": "構文エラー？キーボード触るの今日が初めて？Python入門からやり直しなよ～ {text}",
    "IndentationError": "インデントもそろえられないの？部屋も絶対汚いでしょ～ {text}",
    "TabError": "タブとスペース混ぜるやつのコードとか、触りたくもないんだけど",
    "TimeoutError": "遅すぎてタイムアウト。キミの反応速度とそっくり～",
    "ConnectionError": "繋がらない？ネットにまで無視されてるんじゃない～？ {text}",
    "NotImplementedError": "書きかけのまま動かしたの？いつも中途半端なゴミ～",
    "AssertionError": "自分のassertに自分で負けてる～自分すら説得できないんだ～",
    "StopIteration": "もう何もないってば、欲張りなクソザコ～",
    "RuntimeError": "途中でぶっ壊れた～キミのプロジェクトの進捗とおんなじ～ {text}",
    "OverflowError": "数字デカすぎ。「常識的な範囲」って概念ないの～？",
    "UnicodeError": "エンコードもまともにできないとか、文字化け人生～ {text}",
    "Warning": "警告無視して、あとで泣きついてこないでよね～ {text}",
    "ExceptionGroup": "まとめて爆発とか、エラー食べ放題でもやってるの～？ {text}",
    "JSONDecodeError": "これをJSONって呼ぶの、恥ずかしくない？ {text}",
    "OSError": "システムまで壊すとか、破壊力だけは一流だね～ {text}",
}

TEMPLATES = {
    "attr_none": '"{attr}"？それ None だよ！return 書き忘れとか、見てるこっちが頭抱えるんだけど～',
    "attr_module": '"{module}" に "{attr}" なんてないよ。ドキュメント読めないの～？',
    "attr_obj": '"{type}" に "{attr}" なんてあるわけないじゃん。API捏造しないでよゴミ～',
    "name": '"{name}" って誰？定義もしてないのに使うとか、頭の中お花畑なの～？',
    "unbound": '"{name}" に値入れる前に使うとか、何焦ってんの？（global／nonlocal 忘れでしょ、ゴミ）',
    "import_name": '"{module}" に "{name}" なんてないよ。スペルもまともに打てないんだ～',
    "module": '"{module}"？入ってないよゴミ！pip install も打てないの～？',
    "key": "{key}？そんなキーないよ。自分で入れたもの全部忘れるとか、金魚の脳みそ～",
    "index_range": "{type} の範囲外。長さ知らないの？それとも数え方知らないの？",
    "index_pop_empty": "{type} 空っぽなのに pop とか、掘り尽くしてまだ掘るの？欲張りなゴミ～",
    "type_too_many": "{func} は {expected} 個なのに {given} 個も渡すとか。シグネチャ読めないならコード書くのやめたら～？",
    "type_missing": "{func} に引数 {count} 個足りないよ：{args}。いつも何か足りないクソザコ～",
    "type_unexpected_kw": '{func} に "{arg}" なんてないよ。妄想の引数～？',
    "type_concat": "{left} と {right} を + とか、型変換もできないの？入門書読み直しなよ～",
    "type_operand": '"{left}" {op} "{right}"？何その宇宙数学、見てて目が痛いんだけど～',
    "type_compare": '"{left}" と "{right}" で大小比較とか、ロジックまで壊れてるの～？',
    "type_not_callable": '"{type}" は関数じゃないってば。カッコつけて願い事でもしてるの？',
    "type_not_subscriptable": '"{type}" に [] は使えないよ。また return 忘れの None でしょ、ゴミ～',
    "type_not_iterable": '"{type}" はループできないよ。頭使いなよ～',
    "type_unhashable": '"{type}" はキーにできないの。hashable の意味も知らないんだ～',
    "val_int": "{value} のどこが数字なの？その目、飾り～？",
    "val_float": "{value} は数字じゃないよ。それを float() に投げる勇気だけは褒めてあげる、ゴミ～",
    "val_unpack_many": "値多すぎ。変数 {expected} 個しか用意してないとか、算数もできないの～",
    "val_unpack_few": "{expected} 個欲しいのに {got} 個。いつも詰めが甘いね～",
    "path_not_found": '"{path}" なんて存在しないよ。パスも人生も迷子だね～',
    "path_permission": '"{path}" の権限ないよ。身の程知りなよ～',
    "decode": '"{codec}" じゃ {pos} 番目の {byte} が読めないって。エンコードも間違える文字化けゴミ～',
    "syn_never_closed": "'{char}' 開けっぱなし。始めたら終わらせない、キミの個人開発とおんなじ～",
    "syn_unterminated": "文字列のクォート閉じてないとか、低レベルすぎて笑う気も起きない～",
    "syn_colon": "コロン抜けてるよ。その目、飾りなの～？",
    "syn_invalid_char": "'{char}'（U+{code}）全角混ざってるよ。IMEの切り替えもできないの、ゴミ～",
    "syn_eq": "比較に = ？イコール1個と2個の区別もつかないとか、出直しなよ～",
    "ind_expected_after": "{line} 行目の {what} の後インデントなし。コロンの後スカスカ、キミの頭みたい～",
    "ind_unexpected": "謎インデント。コードの見た目がゴミ屋敷～",
    "ind_unindent": "インデントがどの段にも合ってない。タブとスペース混ぜたでしょゴミ～",
    "json": "JSON の {line} 行目 {col} 列目で壊れてる。これをJSONって呼ぶの？",
    "http_404": "404。URLも間違えるとか、人生も道に迷ってそう～ {text}",
    "assert_msg": "「{msg}」——自分のassertで自爆とか、ウケる～",
}

SUGGESTIONS = {
    "suggest": "（'{name}' だよ。スペルまで教えてもらわないとダメなの、ゴミ～）",
    "suggest_import": "（import {name} も書けないの、クソザコ～）",
}

build(L, SIMPLE, TEMPLATES, SUGGESTIONS, persona=P, complete=False)
