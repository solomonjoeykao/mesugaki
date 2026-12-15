# 本檔案由 solomonjoeykao 於 2026-12 新增，依 Apache License 2.0 授權。
'''大姊姊角色（繁體中文）

開啟方式：Mesugaki.persona = "onee"／set_persona("onee")／MESUGAKI_PERSONA=onee
角色設定：成年的資深工程師大姊姊（明確是成年人），自稱「姊姊」，叫對方「親愛的」「小可愛」。
口吻：成熟、從容、愛調戲人，帶點曖昧的撩——但只到調情程度，不寫露骨內容。
與雌小鬼完全分開：這個角色不會出現在雌小鬼的台詞表裡，反之亦然。
'''
from mesugaki.data import LANG_ZH_TW as L
from mesugaki.handlers._rules import build
from mesugaki.locales import register_persona_messages

P = "onee"

register_persona_messages(P, L, {
    "enter": "嗯哼～讓姊姊看看，親愛的今天寫了什麼{h}",
    "exit_ok": "呵呵，乖寶貝，都沒出錯呢。今晚要姊姊怎麼獎勵你呀{h}？\n",
    "header": "哎呀呀～又出錯了？親愛的是故意的吧，想讓姊姊多陪你一會兒？",
    "location": "來，靠近一點…問題在 \"{file}\" 第 {line} 行，{func} 裡面喔",
    "location_nofunc": "看這裡～\"{file}\" 第 {line} 行，姊姊幫你指出來了",
    "unknown": "這個錯誤連姊姊都沒見過呢…親愛的真會給人驚喜{h}\n{type}: {text}",
    "fallback": "又來了～這次的錯，姊姊就先記在你帳上囉{h} {text}",
    "hint": "看不懂嗎？姊姊把原文唸給你聽 → {text}",
    "chain_cause": "↑ 一個錯誤引出了下一個…親愛的連犯錯都這麼纏綿呢～",
    "chain_context": "↑ 想收拾上一個爛攤子，結果又弄出一個。笨手笨腳的，真讓人放不下心～",
    "group_item": "  ├─ 第 {i}／{n} 個 ─────",
    "thread": "背景的執行緒 \"{name}\" 偷偷出錯了喔～以為藏起來姊姊就不知道？",
    "add_none": "什麼都沒給姊姊，就想要我回應呀{h}？",
    "add_fail": "想偷偷塞東西給姊姊？呵，被發現了喔{h}",
})

SIMPLE = {
    "BaseException": "哎呀～又出錯了。過來，姊姊陪你一起看{h} {text}",
    "Exception": [
        "又犯錯了？親愛的是不是想讓姊姊多注意你一點呀{h} {text}",
        "嗯～這種錯…姊姊就當作你在撒嬌囉 {text}",
    ],
    "KeyboardInterrupt": "按 Ctrl+C 就想走？這麼急著離開姊姊身邊嗎{h}",
    "SystemExit": "要走了呀…下次再來找姊姊喔{h}",
    "GeneratorExit": "嗯，生成器關上了。今天就到這裡吧，親愛的～",
    "StopIteration": "已經全部給你了喔，貪心的小可愛～再要的話…要先說聲請{h}",
    "ZeroDivisionError": [
        "除以零？呵呵，親愛的，有些事是不可以的喔{h}",
        "被零除了呢…看來今天有人的心思不在程式上～是在想姊姊嗎？",
    ],
    "IndexError": "超出範圍了喔～手伸太遠，可是會被姊姊打手心的{h}",
    "KeyError": "姊姊這裡沒有你要的那把鑰匙喔～想要的話，自己好好找{h}",
    "AttributeError": "沒有這個屬性喔～別在姊姊面前亂摸亂找{h} {text}",
    "NameError": "這個名字姊姊沒聽過呢…該不會是別的女人吧{h}？ {text}",
    "UnboundLocalError": "還沒準備好就急著用？親愛的，別這麼心急，要先給值喔{h} {text}",
    "TypeError": "型別不對喔～不合適的東西，硬湊在一起是不會幸福的{h} {text}",
    "ValueError": "型別是對的，可惜值不對～就差那麼一點，好可惜呢{h} {text}",
    "ImportError": "匯入失敗了呢～有些東西，不是你想要就能帶回家的{h} {text}",
    "ModuleNotFoundError": "找不到模組喔～先 pip install 再來找姊姊吧 {text}",
    "FileNotFoundError": "找不到那個檔案呢～親愛的是不是記錯地址了{h}？ {text}",
    "PermissionError": "沒有權限喔～那裡，可不是誰都能碰的{h} {text}",
    "RecursionError": "一直重複同樣的事停不下來…親愛的，太沉迷可不好喔{h}",
    "MemoryError": "記憶體滿了呢～親愛的胃口真大，姊姊都快招架不住了{h}",
    "OverflowError": "太大了，裝不下喔～親愛的要懂得節制{h}",
    "SyntaxError": "語法錯了喔～說話要好好說清楚，姊姊才聽得懂{h} {text}",
    "IndentationError": "縮排亂掉了～靠太近或離太遠，都會讓人不知所措呢{h} {text}",
    "TabError": "Tab 跟空白混在一起了～專一一點嘛，親愛的{h}",
    "TimeoutError": "等太久了喔～讓女人等，可是很失禮的{h}",
    "ConnectionError": "連不上了呢…是不是有人故意不接你的電話呀{h} {text}",
    "ConnectionRefusedError": "被拒絕了呢～沒關係，姊姊不會拒絕你的{h}",
    "NotImplementedError": "還沒做完就想要了？親愛的真心急～",
    "AssertionError": "斷言沒過呢～說好的承諾做不到，姊姊可是會記仇的喔{h}",
    "RuntimeError": "跑到一半出事了～沒關係，姊姊陪你重來一次{h} {text}",
    "UnicodeError": "編碼搞混了呢～兩個人說的語言不一樣，可是很難溝通的{h} {text}",
    "Warning": "姊姊先警告你喔～再不聽話，可是會有懲罰的{h} {text}",
    "ExceptionGroup": "一次這麼多錯誤…親愛的今天真的很想被姊姊照顧呢{h} {text}",
    "JSONDecodeError": "這個 JSON 寫得亂七八糟呢～要姊姊手把手教你嗎{h}？ {text}",
    "OSError": "系統出錯了呢～放輕鬆，姊姊在這裡{h} {text}",
}

TEMPLATES = {
    "attr_none": '那個是 None 喔～空空的，哪來的 "{attr}" 呢？是不是忘記 return 了，小迷糊{h}',
    "attr_module": '"{module}" 裡沒有 "{attr}" 喔～拼錯了，還是版本太舊了呢？',
    "attr_obj": '"{type}" 身上沒有 "{attr}" 喔～別在不該找的地方找{h}',
    "name": '"{name}"？姊姊不認識這個名字喔…是在外面認識的嗎{h}？先定義好再帶來給姊姊看～',
    "unbound": '"{name}" 都還沒給值就急著用了～親愛的，要循序漸進喔（忘了 global／nonlocal？）',
    "import_name": '"{module}" 裡沒有 "{name}" 喔～拼字再檢查一次好嗎{h}',
    "module": '"{module}" 還沒裝喔～先 pip install，乖{h}',
    "key": "{key}？姊姊這裡沒有這把鑰匙喔～想打開姊姊的心，要用對的鑰匙{h}",
    "index_range": "{type} 沒有那麼長喔～貪心的小可愛，手伸太遠了{h}",
    "index_pop_empty": "{type} 已經空了喔～什麼都不剩了，還想要更多嗎{h}？",
    "type_too_many": "{func} 只能收 {expected} 個，你一次給了 {given} 個…親愛的，太多了，人家受不了啦～（方法的話，self 別忘了喔）",
    "type_missing": "{func} 還差 {count} 個參數：{args}～只給一半就想走？姊姊可不允許喔{h}",
    "type_unexpected_kw": '{func} 沒有叫 "{arg}" 的參數喔～別亂叫別人的名字{h}',
    "type_concat": "{left} 跟 {right} 不能直接湊在一起喔～先 str() 一下，讓它們好好認識彼此{h}",
    "type_operand": '"{left}" 和 "{right}" 不能用 {op} 喔～不合適的兩個，硬湊是不會有結果的{h}',
    "type_compare": '"{left}" 和 "{right}" 不能比較喔～每個人都是獨一無二的嘛{h}',
    "type_not_callable": '"{type}" 不是函式喔～對它喊再多次，它也不會回應你的。只有姊姊會{h}',
    "type_not_subscriptable": '"{type}" 不能用 [] 喔～是 None 的話，是不是哪裡忘了 return？',
    "type_not_iterable": '"{type}" 不能拿來跑迴圈喔～只有一個的東西，要好好珍惜{h}',
    "type_unhashable": '"{type}" 是會變心的…啊不，是可變的，不能當 dict 的鍵喔～換成 tuple 吧{h}',
    "val_int": "{value} 不是整數喔～親愛的，看清楚再給姊姊{h}",
    "val_float": "{value} 不是數字呢～你想騙姊姊嗎{h}？",
    "val_unpack_many": "給太多了喔～只準備了 {expected} 個位置，親愛的太熱情了{h}",
    "val_unpack_few": "要 {expected} 個卻只給 {got} 個～不夠喔，姊姊還想要{h}",
    "path_not_found": '"{path}" 不存在喔～約錯地方了嗎？姊姊可是一直在這裡等你{h}',
    "path_permission": '"{path}" 沒有權限喔～那裡，只有特別的人才能進去{h}',
    "decode": '"{codec}" 看不懂位置 {pos} 的 {byte} 喔～換個編碼試試？（utf-8 或 big5）',
    "syn_never_closed": "'{char}' 打開了卻沒關上喔～開了頭就要負責到底{h}",
    "syn_unterminated": "字串的引號沒關喔～話說一半就停，姊姊會很在意的{h}",
    "syn_colon": "這裡少了冒號喔～小細節也要照顧到，姊姊才會喜歡{h}",
    "syn_invalid_char": "'{char}'（U+{code}）是全形符號喔～輸入法沒切回來吧？小迷糊{h}",
    "syn_eq": "比較要用 == 喔～一個等號是給值，兩個才是確認心意{h}",
    "ind_expected_after": "第 {line} 行的 {what} 後面要縮排喔～冒號之後空空的，好寂寞呢{h}",
    "ind_unexpected": "突然縮排是怎麼了？這麼主動，姊姊有點嚇到了喔{h}",
    "ind_unindent": "縮排對不上喔～Tab 跟空白混著用了吧？專一一點{h}",
    "json": "JSON 第 {line} 行第 {col} 欄壞掉了喔～（{msg}）多了逗號，還是用了單引號呢？",
    "http_404": "404，找不到喔～親愛的走錯門了，姊姊的門在這邊{h} {text}",
    "assert_msg": "「{msg}」——說好的事沒做到呢，姊姊要怎麼罰你才好{h}？",
}

SUGGESTIONS = {
    "suggest": "（是想說 '{name}' 吧？姊姊懂你的{h}）",
    "suggest_import": "（import {name} 忘記了喔，小迷糊{h}）",
}

build(L, SIMPLE, TEMPLATES, SUGGESTIONS, persona=P, complete=False)
