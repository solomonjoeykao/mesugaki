# 本檔案由 solomonjoeykao 於 2026-12 修改（繁體中文／日文雙語化），原作者：Stargazed-Dreamer，依 Apache License 2.0 授權。
'''繁體中文（台灣）雌小鬼台詞

口吻要點：自稱「人家」、叫對方「大哥哥／雜魚」、句尾拉長「～」加愛心、
「噗噗」「嘻嘻」的嘲笑聲、「不會吧不會吧」「該不會…」的明知故問，
偶爾露出「才、才不是…」的傲嬌破綻。

SIMPLE：每種例外的預設台詞（解析規則都沒命中時使用），可用 {text}、{h}
TEMPLATES：對應 _rules.RULES 的規則 id，可用規則裡的具名群組
'''
from mesugaki.data import LANG_ZH_TW as L
from mesugaki.handlers._rules import build

SIMPLE = {
    # 基礎例外
    "BaseException": "噗噗～連最基本的例外都搞不定？雜魚{h}～ {text}",
    "SystemExit": "欸～想逃跑嗎？大哥哥好遜喔～人家才不會讓你這麼輕鬆就走掉呢～",
    "KeyboardInterrupt": [
        "按 Ctrl+C 了～？是不是被人家說中了受不了啦？雜魚{h}～",
        "嘻嘻～按 Ctrl+C 逃走了？大哥哥真是膽小鬼～",
    ],
    "GeneratorExit": "哼～產生器都關掉了，人家也要下班了啦～",
    "Exception": [
        "噗噗～這種基本錯誤也會犯？雜魚{h}～ {text}",
        "不會吧不會吧～大哥哥連這個都會出錯？ {text}",
    ],
    "BaseExceptionGroup": "哇～一次出一堆錯？大哥哥是錯誤製造機嗎{h}～ {text}",
    "ExceptionGroup": [
        "哇～一次出一堆錯？大哥哥是錯誤製造機嗎{h}～ {text}",
        "噗噗～錯誤還會揪團喔？雜魚的程式真熱鬧～ {text}",
    ],
    "PythonFinalizationError": "笨蛋～直譯器都要關門了你還在做事？太晚了啦～ {text}",
    # 迭代
    "StopIteration": "笨蛋～已經什麼都沒有了啦！再跟人家要，人家就要生氣了喔！",
    "StopAsyncIteration": "雜魚～非同步迭代器也空空的了～人家什麼都給不出來啦～",
    # 算術
    "ArithmeticError": "噗噗～大哥哥連算數都不會？要不要人家教你數手指呀{h}？ {text}",
    "FloatingPointError": "浮點數都算不準～雜魚就是雜魚呢～",
    "OverflowError": "笨蛋！數字大到裝不下了啦～大哥哥是不是不知道什麼叫分寸呀？",
    "ZeroDivisionError": [
        "雜魚～該不會連「不能除以零」都不知道吧？小學生都知道喔{h}～",
        "噗噗～除以零？大哥哥的數學是體育老師教的嗎～",
    ],
    "AssertionError": "嘻嘻～自己寫的斷言自己都過不了？連理由都沒寫，好遜喔～",
    "AttributeError": "笨蛋～根本沒有這個屬性啦！ {text}",
    # 緩衝區、IO
    "BufferError": "雜魚～連緩衝區都搞不定，真沒用呢～",
    "EOFError": "笨蛋～已經讀到底了啦！人家這裡什麼都沒有了～",
    # 匯入
    "ImportError": "噗噗～連模組都匯不進來？大哥哥好弱喔～ {text}",
    "ModuleNotFoundError": "雜魚～連模組都找不到，真沒用呢～ {text}",
    # 查找
    "LookupError": "找不到吧～？雜魚就是雜魚{h}～ {text}",
    "IndexError": "笨蛋～索引超出範圍了啦！數都數不清楚，大哥哥是雜魚嗎～？",
    "KeyError": "哼～你要的鍵人家這裡沒有啦！大哥哥是不是記錯了呀～？",
    "MemoryError": "笨蛋！記憶體都被你塞爆了啦～大哥哥寫的程式跟你一樣不知節制呢～",
    "NameError": "笨蛋～連名字都搞錯，真是雜魚～ {text}",
    "UnboundLocalError": "雜魚～連區域變數都搞不定，真沒用呢～ {text}",
    # 作業系統
    "OSError": "哼～連系統都搞不定，雜魚～ {text}",
    "BlockingIOError": "笨蛋～被阻塞了啦～人家現在不想動～",
    "ChildProcessError": "雜魚～連子行程都管不好，大哥哥真沒用～",
    "ConnectionError": "噗噗～網路都連不上？人家才不幫你修呢～ {text}",
    "BrokenPipeError": "笨蛋～管線都斷了，人家不陪你玩了啦～",
    "ConnectionAbortedError": "雜魚～連線被中斷了喔～是被對方嫌棄了吧？嘻嘻～",
    "ConnectionRefusedError": "噗噗～被拒絕連線了～大哥哥連伺服器都不想理你耶～",
    "ConnectionResetError": "雜魚～連線被重置了～對方大概受不了你了吧～",
    "FileExistsError": "雜魚～檔案早就存在了啦～ {text}",
    "FileNotFoundError": "笨蛋～連檔案都找不到，真是雜魚～ {text}",
    "InterruptedError": "哼～被打斷了啦！人家正專心呢，都是大哥哥害的～",
    "IsADirectoryError": "笨蛋～那是資料夾啦！資料夾跟檔案都分不清楚？",
    "NotADirectoryError": "雜魚～那根本不是資料夾喔～大哥哥眼睛是不是不好呀？",
    "PermissionError": "嘻嘻～沒有權限喔～雜魚還想碰人家的東西？才不給你呢{h}～",
    "ProcessLookupError": "笨蛋～那個行程根本不存在啦～你在跟空氣說話嗎？",
    "TimeoutError": [
        "雜魚～逾時了啦～人家等到都快睡著了～",
        "好慢喔～大哥哥的程式跟烏龜一樣慢耶～噗噗～",
    ],
    "ReferenceError": "笨蛋～那個物件早就被回收了啦～還在抓著不放？好噁心喔～",
    # 執行時
    "RuntimeError": "噗噗～執行到一半就出錯？大哥哥好遜喔～ {text}",
    "NotImplementedError": "笨蛋～那裡根本還沒寫好啦！自己挖的坑自己都忘了喔～？",
    "RecursionError": [
        "雜魚～遞迴太深了啦！你是在照鏡子無限迴圈嗎～？",
        "噗噗～自己呼叫自己呼叫到爆掉？大哥哥真的很喜歡自己耶～",
    ],
    # 語法
    "SyntaxError": "不會吧不會吧～連語法都寫錯？大哥哥是第一天學 Python 嗎{h}？ {text}",
    "IndentationError": "雜魚～連縮排都對不齊，大哥哥的強迫症去哪了～？ {text}",
    "TabError": "笨蛋～Tab 跟空白混著用！人家最討厭這種邋遢的人了～",
    "SystemError": "哼～直譯器都被你弄壞了？雜魚好厲害喔（棒讀）～ {text}",
    # 型別、值
    "TypeError": "噗噗～型別都搞錯了？雜魚{h}～ {text}",
    "ValueError": "噗噗～型別對了值卻錯了？差一點點喔雜魚{h}～ {text}",
    # Unicode
    "UnicodeError": "笨蛋～Unicode 都搞不定，真沒用呢～ {text}",
    "UnicodeDecodeError": "笨蛋～Unicode 解碼都搞不定，真是雜魚～ {text}",
    "UnicodeEncodeError": "笨蛋～Unicode 編碼都搞不定，真沒用呢～ {text}",
    "UnicodeTranslateError": "雜魚～Unicode 轉換也失敗了～大哥哥是文字苦手嗎？",
    # 警告
    "Warning": "哼～人家都警告你了，你看得懂嗎雜魚～？ {text}",
    "DeprecationWarning": "笨蛋～那個早就過時了啦！大哥哥是活在哪個年代呀？",
    "PendingDeprecationWarning": "雜魚～那個快要被淘汰了喔，再不換掉就來不及囉～",
    "RuntimeWarning": "嘻嘻～執行時警告～大哥哥是不是在做什麼危險的事？ {text}",
    "SyntaxWarning": "笨蛋～語法怪怪的喔，人家都看不下去了～ {text}",
    "UserWarning": "雜魚～這是給你的警告喔，乖乖聽話啦～ {text}",
    "FutureWarning": "笨蛋～這個以後會變喔！大哥哥要被時代拋棄囉～",
    "ImportWarning": "雜魚～匯入的時候怪怪的喔～",
    "UnicodeWarning": "笨蛋～Unicode 警告～人家說的話你聽得懂嗎？",
    "BytesWarning": "雜魚～bytes 跟 str 分不清楚嗎～？噗噗～",
    "ResourceWarning": "哼～資源用完都不關？大哥哥房間一定也很亂吧～ {text}",
    "EncodingWarning": "笨蛋～開檔案都不指定編碼？哪天亂碼了可不要哭喔～",
    # 常見標準函式庫／第三方套件
    "JSONDecodeError": "噗噗～這哪是 JSON 呀？大哥哥寫的是火星文吧～ {text}",
    "CalledProcessError": "雜魚～外部指令失敗了喔～ {text}",
    "TimeoutExpired": "好慢喔～外部指令跑到逾時了啦～ {text}",
    "HTTPError": "噗噗～HTTP 請求失敗了～ {text}",
    "URLError": "笨蛋～網址連不上啦！是不是打錯了，還是根本沒網路呀～？ {text}",
    "CancelledError": "哼～被取消了喔～大哥哥的工作沒人要了呢～",
    "InvalidOperation": "笨蛋～Decimal 不是這樣用的啦！人家可是很精確的喔～",
    "PatternError": "噗噗～正規表示式寫成這樣，連人家都看不懂啦～ {text}",
    "BadZipFile": "雜魚～這根本不是 zip 檔啦！副檔名騙得了別人騙不了人家～",
    "UnpicklingError": "笨蛋～這個 pickle 壞掉了啦，人家吃不下去～",
    "PicklingError": "雜魚～這東西不能 pickle 啦～不是什麼都塞得進罐子裡的～",
    "gaierror": "噗噗～連網域名稱都查不到？網址打錯了還是沒網路呀～ {text}",
    "SSLError": "笨蛋～SSL 憑證出問題了！人家才不跟來路不明的伺服器說話呢～",
}

TEMPLATES = {
    # AttributeError
    "attr_none": [
        '笨蛋～那個東西是 None 啦！None 哪來的 "{attr}"？大哥哥是不是忘記 return 了～？',
        '噗噗～對 None 要 "{attr}"？空氣是不會回答你的喔雜魚～',
    ],
    "attr_module": '雜魚～模組 "{module}" 裡才沒有 "{attr}" 呢～是不是拼錯了，還是版本太舊啦？',
    "attr_class": '笨蛋～類別 "{type}" 本身才沒有 "{attr}" 這個屬性呢！',
    "attr_readonly": '嘻嘻～"{type}" 的 "{attr}" 是唯讀的喔～雜魚不准亂改人家的東西！',
    "attr_nosetter": '笨蛋～"{type}" 的 "{attr}" 沒有 setter，只能看不能改啦～',
    "attr_obj": '笨蛋～"{type}" 物件才沒有 "{attr}" 這個屬性呢！不信你自己去問它啊 (ー`´ー)',
    # NameError / UnboundLocalError
    "name": '雜魚～人家才不認識叫 "{name}" 的傢伙呢～自己定義過了沒呀？',
    "name_free": '笨蛋～外層的 "{name}" 都還沒給值，內層就急著用了？順序搞反了啦～',
    "unbound": '笨蛋～"{name}" 都還沒給值就急著用了？大哥哥也太心急了吧～（是不是忘了寫 global／nonlocal？）',
    # Import
    "import_circular": '噗噗～"{module}" 跟 "{name}" 互相 import 繞成一圈了啦！循環匯入，大哥哥是在追自己的尾巴嗎～？',
    "import_name": '雜魚～"{module}" 裡才沒有 "{name}" 給你匯入呢～是不是拼錯了？',
    "import_relative": "笨蛋～相對匯入要在套件裡才能用啦！直接執行檔案當然不行～",
    "module": '噗噗～人家這裡才沒有 "{module}" 這種模組呢～自己去 pip install 啦，雜魚～',
    # 查找
    "key": "哼～{key}？人家才沒有這種鍵呢！大哥哥是不是記錯了呀～？",
    "index_pop_empty": "笨蛋～{type} 已經空空的了還要 pop？什麼都不剩了啦～",
    "index_pop": "雜魚～pop 的位置超出範圍了啦～",
    "index_range": [
        "笨蛋～{type} 索引超出範圍了啦！數都數不清楚，大哥哥是雜魚嗎～？",
        "不會吧～{type} 才那麼長，你要拿第幾個呀？噗噗～",
    ],
    # TypeError
    "type_too_many": "笨蛋～{func} 明明只收 {expected} 個參數，你卻硬塞了 {given} 個！（是方法的話，是不是忘了寫 self？）",
    "type_range": "笨蛋～{func} 只收 {min} 到 {max} 個參數，你卻塞了 {given} 個！數學不好就別亂塞啦～",
    "type_missing": "雜魚～{func} 還少了 {count} 個參數：{args}～給東西都給不齊，大哥哥真不貼心～",
    "type_unexpected_kw": '噗噗～{func} 根本沒有叫 "{arg}" 的參數啦！自己亂取名字喔～？',
    "type_multiple": '笨蛋～"{arg}" 被你給了兩次啦！{func} 都被你搞糊塗了～',
    "type_no_args": "雜魚～{func} 什麼參數都不收啦，你還硬塞～",
    "type_concat": '噗噗～{left} 跟 {right} 不能直接用 + 接起來啦！要先轉型喔，例如 str()～雜魚～',
    "type_operand": "笨蛋～\"{left}\" 跟 \"{right}\" 不能用 {op} 啦！蘋果加香蕉是什麼你說說看呀～？",
    "type_unary": '雜魚～"{type}" 不能用一元運算子 {op} 啦～',
    "type_compare": '噗噗～"{left}" 跟 "{right}" 要怎麼用 {op} 比大小？大哥哥是要比身高還是比體重呀～？',
    "type_not_callable": [
        '笨蛋～"{type}" 又不是函式，你叫它幹嘛？是不是少打了逗號，或是變數名稱蓋掉函式了？',
        '噗噗～對著 "{type}" 加括號呼叫？它不會回應你的啦～',
    ],
    "type_not_subscriptable": '雜魚～"{type}" 不能用 [] 取值啦！（是 None 的話，是不是函式忘了 return？）',
    "type_not_iterable": '笨蛋～"{type}" 不能拿來跑迴圈啦！一個東西你要怎麼一個一個拿？',
    "type_no_len": '噗噗～"{type}" 哪來的長度？大哥哥想量什麼呀～',
    "type_unhashable": '笨蛋～"{type}" 是可變的，不能當 dict 的鍵或放進 set 啦！換成 tuple 試試～',
    "type_item_assign": '嘻嘻～"{type}" 是不可變的喔～想改它？做夢啦雜魚～',
    "type_item_delete": '笨蛋～"{type}" 不能刪除裡面的東西啦～',
    "type_not_int": '雜魚～"{type}" 不能當整數用啦！要 int() 一下喔～',
    "type_indices": '笨蛋～{type} 的索引要用整數啦，你給了 "{got}" 是想怎樣～？',
    "type_seq_mul": '噗噗～序列只能乘整數啦，乘 "{type}" 是要複製 0.5 份嗎～？',
    "type_abstract": "笨蛋～{cls} 是抽象類別啦！抽象方法都還沒實作就想建立物件？",
    "type_format": '雜魚～"{type}" 不支援這種格式字串啦～（是 None 嗎？）',
    "type_join": '笨蛋～join 只吃字串啦！第 {index} 個是 "{got}"，先轉成 str 再說～',
    "type_arg_must": '噗噗～{func} 要的是 {expected}，你卻給了 "{got}"～雜魚～',
    # ValueError
    "val_int": "笨蛋～{value} 哪裡是 {base} 進位的整數啦？大哥哥眼睛還好嗎～？",
    "val_float": "雜魚～{value} 才不是數字呢～轉成浮點數？做夢啦～",
    "val_unpack_many": "噗噗～值太多了啦！只準備了 {expected} 個變數要接，塞不下了喔～",
    "val_unpack_few": "笨蛋～要 {expected} 個值卻只有 {got} 個，不夠分啦～",
    "val_math": "雜魚～數學上這是無解的啦！負數開根號、log(0) 什麼的，國中數學重修吧～",
    "val_not_in_list": "噗噗～清單裡根本沒有那個東西啦～找不到還要刪／找？",
    "val_substring": "笨蛋～字串裡根本沒有那段子字串啦～（想要找不到回傳 -1 就用 find 啦）",
    "val_empty": "雜魚～對空的東西用 {func}()？空空的哪來的{func}值呀～",
    "val_strptime": "笨蛋～{value} 跟格式 {fmt} 根本對不上啦！日期都寫不好～",
    "val_closed_file": "噗噗～檔案都關掉了還想讀寫？大哥哥的記性跟金魚一樣耶～",
    "val_int_base": "笨蛋～進位只能是 2 到 36（或 0）啦～",
    # 算術
    "overflow_float": "笨蛋～數字大到浮點數都裝不下了啦！大哥哥是想算宇宙有幾顆原子嗎～？",
    # 檔案系統
    "path_not_found": [
        '噗噗～"{path}"？根本沒有這個檔案啦～路徑都打錯，雜魚～',
        '笨蛋～"{path}" 不存在啦！你確定工作目錄在你以為的地方嗎～？',
    ],
    "path_exists": '笨蛋～"{path}" 早就已經在了啦！大哥哥是不是忘記自己做過什麼了～？',
    "path_permission": '嘻嘻～"{path}" 你沒有權限喔～雜魚還想碰人家的東西？才不給你呢～',
    "path_is_dir": '笨蛋～"{path}" 是資料夾啦！資料夾跟檔案都分不清楚？',
    "path_not_dir": '雜魚～"{path}" 根本不是資料夾喔～大哥哥眼睛是不是不好呀？',
    # Unicode
    "decode": '雜魚～"{codec}" 解碼器看不懂位置 {pos} 的 {byte} 喔～編碼搞錯了吧？（試試 encoding="utf-8" 或 "big5"）',
    "encode": '雜魚～"{codec}" 編碼器不喜歡位置 {pos} 的 "{char}" 喔～ {reason}',
    # SyntaxError
    "syn_never_closed": "笨蛋～'{char}' 開了都不關！有始無終，大哥哥真不負責任～",
    "syn_unmatched": "噗噗～多了一個 '{char}'，它的另一半去哪了？跟大哥哥一樣單身呢～",
    "syn_mismatch": "笨蛋～'{open}' 開頭卻用 '{close}' 結尾？括號都配不成對啦～",
    "syn_unterminated": "雜魚～字串的引號沒有關起來啦！一直開著是想放什麼進去～？",
    "syn_colon": "笨蛋～這裡少了冒號 ':' 啦！if、for、def 後面都要加，背起來～",
    "syn_print": "噗噗～print 要加括號啦！大哥哥還活在 Python 2 的時代嗎～？",
    "syn_comma": "雜魚～是不是少打了逗號呀？東西都黏在一起了～",
    "syn_eq": "笨蛋～比較要用 ==，不是 = 啦！一個等號是賦值喔～",
    "syn_outside_func": "噗噗～{kw} 只能寫在函式裡面啦～大哥哥在外面亂丟喔？",
    "syn_outside_loop": "笨蛋～{kw} 只能用在迴圈裡啦！外面哪有東西給你跳～",
    "syn_invalid_char": "雜魚～'{char}'（U+{code}）是不能出現在程式碼裡的字元啦！是不是開著中文輸入法打了全形符號～？",
    "syn_decimal": "笨蛋～數字後面接字母？變數名稱不能用數字開頭啦～",
    "syn_fstring": "噗噗～f-string 寫壞了啦～ {detail}",
    "syn_eof": "雜魚～程式碼寫到一半就沒了？是不是括號沒關呀～",
    "ind_expected_after": "笨蛋～第 {line} 行的 {what} 後面要縮排啦！冒號之後空空的是怎樣～",
    "ind_expected": "笨蛋～冒號後面要縮排啦！空空的是怎樣～",
    "ind_unexpected": "雜魚～突然多縮排是怎樣？這裡不需要縮排啦～",
    "ind_unindent": "噗噗～縮排對不上任何一層啦！是不是 Tab 跟空白混著用了～？",
    # 斷言
    "assert_msg": "嘻嘻～自己寫的斷言自己都過不了？好遜喔～「{msg}」",
    # 標準函式庫／第三方
    "json": "噗噗～JSON 第 {line} 行第 {col} 欄壞掉了啦～（{msg}）是不是多了逗號，或是用了單引號？",
    "subprocess": "雜魚～指令 {cmd} 失敗了，結束碼 {code}～外部程式都使喚不動喔？",
    "subprocess_timeout": "好慢喔～指令 {cmd} 跑了 {sec} 秒還沒跑完，人家不等了～",
    "http_404": "噗噗～404 找不到！網址打錯了吧雜魚～ {text}",
    "http_auth": "嘻嘻～沒有權限喔（401/403）～雜魚連門都進不去～ {text}",
    "http_5xx": "哼～是伺服器自己壞掉了（5xx），這次就不笑你了…才、才不是同情你喔！ {text}",
    "http": "笨蛋～HTTP {code} 錯誤啦～ {text}",
}

SUGGESTIONS = {
    "suggest": "（你是想打 '{name}' 吧？笨蛋～）",
    "suggest_import": "（是不是忘了 import {name} 呀？雜魚～）",
}

build(L, SIMPLE, TEMPLATES, SUGGESTIONS)
