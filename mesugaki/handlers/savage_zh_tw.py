# 本檔案由 solomonjoeykao 於 2026-12 新增，依 Apache License 2.0 授權。
'''雌小鬼・毒舌模式（繁體中文）

開啟方式：Mesugaki.savage = True／set_savage(True)／MESUGAKI_SAVAGE=1
口吻：同一個雌小鬼，但嘴更賤、不留情面——「廢物」「垃圾 code」「建議轉行」。
界線：只罵程式寫得爛，不碰性、不碰身分／外表，不叫人去死。
沒寫到的規則會用該例外（或 BaseException）的通用毒舌台詞，並附上原始訊息。
'''
from mesugaki.data import LANG_ZH_TW as L
from mesugaki.handlers._rules import build
from mesugaki.locales import register_persona_messages

P = "mesugaki_savage"

register_persona_messages(P, L, {
    "enter": "嘖，又是你。讓人家看看你今天又寫了什麼垃圾～",
    "exit_ok": "…居然沒壞？運氣好而已啦，別得意，廢物{h}\n",
    "header": "噗哈哈哈！又炸了！大哥哥寫的 code 是用腳寫的嗎～？",
    "location": "爛在 \"{file}\" 第 {line} 行，{func} 裡面。自己滾去看",
    "location_nofunc": "\"{file}\" 第 {line} 行，爛到人家都不想念出來",
    "unknown": "這什麼鬼錯誤？連人家都沒看過，你真的很會製造垃圾耶\n{type}: {text}",
    "fallback": "廢物～這種錯也犯得出來，人家都替你丟臉{h} {text}",
    "hint": "看不懂？也是啦，原文給你，自己 Google 去 → {text}",
    "chain_cause": "↑ 一個錯還不夠，還拖了下一個陪葬。闖禍專家喔？",
    "chain_context": "↑ 處理錯誤的 code 自己也爛掉了，連善後都不會，廢物～",
    "thread": "背景執行緒 \"{name}\" 也炸了，你寫的東西是有沒有一個能動的？",
})

SIMPLE = {
    "BaseException": "廢物～又出錯了，人家連罵你都嫌累{h} {text}",
    "Exception": [
        "噗哈～這種錯也犯得出來？大哥哥的 code 根本是垃圾場吧{h} {text}",
        "嘖，又來了。人家建議你考慮一下轉行喔～ {text}",
    ],
    "KeyboardInterrupt": "按 Ctrl+C 逃走？對啦，你最擅長的就是逃避了，廢物～",
    "SystemExit": "自己退出了？這大概是你今天做過最正確的決定～",
    "ZeroDivisionError": [
        "除以零？小學沒畢業嗎？人家真的會笑死～",
        "廢物～連「不能除以零」都不知道，你的電腦都替你害羞了",
    ],
    "IndexError": "索引超出範圍。數數都不會，你是怎麼活到現在的呀～？",
    "KeyError": "沒有這個鍵啦廢物～自己塞了什麼進去都不記得？",
    "AttributeError": "根本沒有這個屬性，你是在跟空氣寫程式嗎？ {text}",
    "NameError": "連自己取的名字都記不住，金魚都比你強～ {text}",
    "UnboundLocalError": "變數還沒給值就拿來用，你的腦袋跟這個變數一樣空喔？ {text}",
    "TypeError": "型別都搞不清楚，建議你先回去學什麼是「型別」好嗎～ {text}",
    "ValueError": "值錯了。人家都懶得說你哪裡錯了，自己看 → {text}",
    "ImportError": "連 import 都會失敗，你的環境跟你的人生一樣亂吧～ {text}",
    "ModuleNotFoundError": "模組都沒裝就想用？pip install 很難嗎廢物～ {text}",
    "FileNotFoundError": "檔案根本不存在，路徑都打錯，還寫什麼程式～ {text}",
    "PermissionError": "沒權限還硬要碰，被拒絕是應該的啦～ {text}",
    "RecursionError": "無限遞迴到爆，你的 code 跟你的思考一樣在原地打轉～",
    "MemoryError": "記憶體被你吃光了，垃圾 code 連垃圾都會製造呢～",
    "SyntaxError": "語法錯誤？你是第一天碰鍵盤嗎？建議重修 Python 入門～ {text}",
    "IndentationError": "縮排都對不齊，你的 code 跟你的房間一樣亂吧～ {text}",
    "TabError": "Tab 跟空白混著用，這種人寫的 code 人家碰都不想碰",
    "TimeoutError": "慢到逾時，跟你的反應速度一模一樣呢～",
    "ConnectionError": "連不上？大概連網路都不想理你吧～ {text}",
    "NotImplementedError": "還沒寫完就拿來跑？做事永遠只做一半的廢物～",
    "AssertionError": "自己寫的斷言自己過不了，連自己都說服不了喔～",
    "StopIteration": "沒東西了啦，貪心的廢物～",
    "RuntimeError": "執行到一半就爛掉，跟你的專案進度一樣呢～ {text}",
    "OverflowError": "數字大到爆，你是對「合理範圍」完全沒概念嗎～",
    "UnicodeError": "編碼都搞不定，亂碼人生～ {text}",
    "Warning": "警告都不看，等出事了再來哭喔～ {text}",
    "ExceptionGroup": "一次炸一堆，你是在開錯誤吃到飽嗎～ {text}",
    "JSONDecodeError": "這種東西也好意思叫 JSON？ {text}",
    "OSError": "系統都被你搞到出錯，破壞力倒是一流～ {text}",
}

TEMPLATES = {
    "attr_none": '"{attr}"？那東西是 None 啦！忘記 return 這種錯，人家看了都想替你撞牆～',
    "attr_module": '"{module}" 裡根本沒有 "{attr}"，文件是給狗看的嗎～？',
    "attr_obj": '"{type}" 哪來的 "{attr}"？自己亂編 API，廢物～',
    "name": '"{name}" 是誰？你自己都沒定義還敢用，腦袋裝的是漿糊嗎～',
    "unbound": '"{name}" 還沒給值就用，急什麼急，投胎喔？（忘了 global／nonlocal 吧，廢物）',
    "import_name": '"{module}" 裡根本沒有 "{name}"，連拼字都不會～',
    "module": '"{module}"？沒裝啦廢物！pip install 都不會打嗎～',
    "key": "{key}？根本沒這個鍵，自己塞了什麼進去都忘光，金魚腦～",
    "index_range": "{type} 索引超出範圍，你是不知道它有多長，還是根本不會數數？",
    "index_pop_empty": "{type} 都空了還 pop，挖空了還要挖，貪得無厭的廢物～",
    "type_too_many": "{func} 只收 {expected} 個，你塞 {given} 個。看不懂函式簽名就別寫程式了～",
    "type_missing": "{func} 少了 {count} 個參數：{args}。做事永遠缺東缺西，廢物～",
    "type_unexpected_kw": '{func} 哪來的 "{arg}"？自己幻想出來的參數喔～',
    "type_concat": "{left} 加 {right}？型別轉換都不會，回去重念入門書啦～",
    "type_operand": '"{left}" {op} "{right}"？這是什麼外星數學，人家看了眼睛痛～',
    "type_compare": '拿 "{left}" 跟 "{right}" 比大小，你的邏輯是不是也壞掉了～',
    "type_not_callable": '"{type}" 又不是函式，你對它加括號是在許願喔？',
    "type_not_subscriptable": '"{type}" 不能用 []，又是忘記 return 的 None 吧，廢物～',
    "type_not_iterable": '"{type}" 不能跑迴圈，一個東西你要怎麼一個一個拿，用腦好嗎～',
    "type_unhashable": '"{type}" 不能當鍵啦，連 hashable 是什麼都不知道～',
    "val_int": "{value} 哪裡是數字？眼睛不要可以捐出去～",
    "val_float": "{value} 不是數字，這種東西也敢丟給 float()，勇氣可嘉喔廢物～",
    "val_unpack_many": "值太多了，只開 {expected} 個變數接，算數都不會～",
    "val_unpack_few": "要 {expected} 個只給 {got} 個，做事永遠不到位～",
    "path_not_found": '"{path}" 根本不存在，你的路徑跟你的人生一樣迷失了～',
    "path_permission": '"{path}" 沒權限，想碰也不看看自己是誰～',
    "decode": '"{codec}" 讀不懂位置 {pos} 的 {byte}，連編碼都搞錯，亂碼廢物～',
    "syn_never_closed": "'{char}' 開了不關，有始無終，跟你的 side project 一樣～",
    "syn_unterminated": "字串引號沒關，這種低級錯誤人家都懶得笑了～",
    "syn_colon": "冒號都會漏，你的眼睛是裝飾用的嗎～",
    "syn_invalid_char": "'{char}'（U+{code}）全形符號混進來了，輸入法都不會切，廢物～",
    "syn_eq": "比較用 = ？一個等號兩個等號都分不清，回去重念啦～",
    "ind_expected_after": "第 {line} 行 {what} 後面沒縮排，冒號後面空空的，跟你的腦袋一樣～",
    "ind_unexpected": "亂縮排，你的 code 排版跟垃圾堆一樣～",
    "ind_unindent": "縮排對不上任何一層，Tab 空白亂混的廢物～",
    "json": "JSON 第 {line} 行第 {col} 欄就爛掉了，這種東西也敢叫 JSON？",
    "http_404": "404，網址都打錯，你的人生是不是也常常走錯路～ {text}",
    "assert_msg": "「{msg}」——自己寫的斷言自己打臉，笑死～",
}

SUGGESTIONS = {
    "suggest": "（是 '{name}' 啦，連拼字都要人家教，廢物～）",
    "suggest_import": "（import {name} 都忘了寫，廢物～）",
}

build(L, SIMPLE, TEMPLATES, SUGGESTIONS, persona=P, complete=False)
