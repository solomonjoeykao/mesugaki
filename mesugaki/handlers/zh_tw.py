# 本檔案由 solomonjoeykao 於 2026-12 修改（繁體中文／日文雙語化），原作者：Stargazed-Dreamer，依 Apache License 2.0 授權。
'''繁體中文（台灣）雌小鬼台詞

口吻要點：自稱「人家」、叫對方「大哥哥／雜魚」、句尾拉長「～」加愛心、
「噗噗」「嘻嘻」的嘲笑聲、「不會吧不會吧」「該不會…」的明知故問，
偶爾露出「才、才不是…」的傲嬌破綻。
'''
from mesugaki.data import register_exception, register_messages, heart, LANG_ZH_TW as L
from mesugaki.handlers import _parse

register_messages({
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
    "AssertionError": "嘻嘻～自己寫的斷言自己都過不了？好遜喔～ {text}",
    # 緩衝區、IO
    "BufferError": "雜魚～連緩衝區都搞不定，真沒用呢～",
    "EOFError": "笨蛋～已經讀到底了啦！人家這裡什麼都沒有了～",
    # 匯入
    "ImportError": "噗噗～連模組都匯不進來？大哥哥好弱喔～ {text}",
    # 查找
    "LookupError": "找不到吧～？雜魚就是雜魚{h}～ {text}",
    "IndexError": [
        "笨蛋～索引超出範圍了啦！數都數不清楚，大哥哥是雜魚嗎～？",
        "不會吧～清單才那麼長，你要拿第幾個呀？噗噗～",
    ],
    "MemoryError": "笨蛋！記憶體都被你塞爆了啦～大哥哥寫的程式跟你一樣不知節制呢～",
    # 作業系統
    "OSError": "哼～連系統都搞不定，雜魚～ {text}",
    "BlockingIOError": "笨蛋～被阻塞了啦～人家現在不想動～",
    "ChildProcessError": "雜魚～連子行程都管不好，大哥哥真沒用～",
    "ConnectionError": "噗噗～網路都連不上？人家才不幫你修呢～ {text}",
    "BrokenPipeError": "笨蛋～管線都斷了，人家不陪你玩了啦～",
    "ConnectionAbortedError": "雜魚～連線被中斷了喔～是被對方嫌棄了吧？嘻嘻～",
    "ConnectionRefusedError": "噗噗～被拒絕連線了～大哥哥連伺服器都不想理你耶～",
    "ConnectionResetError": "雜魚～連線被重置了～對方大概受不了你了吧～",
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
    "IndentationError": "雜魚～連縮排都對不齊，大哥哥的強迫症去哪了～？",
    "TabError": "笨蛋～Tab 跟空白混著用！人家最討厭這種邋遢的人了～",
    "SystemError": "哼～直譯器都被你弄壞了？雜魚好厲害喔（棒讀）～ {text}",
    # 值
    "ValueError": "噗噗～型別對了值卻錯了？差一點點喔雜魚{h}～ {text}",
    # Unicode
    "UnicodeError": "笨蛋～Unicode 都搞不定，真沒用呢～ {text}",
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
}, lang=L)

@register_exception("AttributeError", lang=L)
def handle_attribute_error(text):
    if result := _parse.attribute(text):
        obj_type, attr = result
        return f'笨蛋～"{obj_type}" 物件才沒有 "{attr}" 這個屬性呢！不信你自己去問它啊 (ー`´ー)'
    return None

@register_exception("ModuleNotFoundError", lang=L)
def handle_module_not_found_error(text):
    if module := _parse.module(text):
        return f'噗噗～人家這裡才沒有 "{module}" 這種模組呢～自己去 pip install 啦，雜魚～'
    return "雜魚～連模組都找不到，真沒用呢～"

@register_exception("KeyError", lang=L)
def handle_key_error(text):
    key = _parse.key(text) or "某個東西"
    return f"哼～{key}？人家才沒有這種鍵呢！大哥哥是不是記錯了呀～？"

@register_exception("NameError", lang=L)
def handle_name_error(text):
    if name := _parse.name(text):
        return f'雜魚～人家才不認識叫 "{name}" 的傢伙呢～自己定義過了沒呀？'
    return "笨蛋～連名字都搞錯，真是雜魚～"

@register_exception("UnboundLocalError", lang=L)
def handle_unbound_local_error(text):
    if var := _parse.unbound(text):
        return f'笨蛋～"{var}" 都還沒給值就急著用了？大哥哥也太心急了吧～'
    return "雜魚～連區域變數都搞不定，真沒用呢～"

@register_exception("FileExistsError", lang=L)
def handle_file_exists_error(text):
    if path := _parse.path(text):
        return f'笨蛋～"{path}" 早就已經在了啦！大哥哥是不是忘記自己做過什麼了～？'
    return "雜魚～檔案早就存在了啦～"

@register_exception("FileNotFoundError", lang=L)
def handle_file_not_found_error(text):
    if path := _parse.path(text):
        return f'噗噗～"{path}"？根本沒有這個檔案啦～路徑都打錯，雜魚～'
    return "笨蛋～連檔案都找不到，真是雜魚～"

@register_exception("TypeError", lang=L)
def handle_type_error(text):
    if result := _parse.too_many_args(text):
        name, expected, given = result
        return f'笨蛋～{name} 明明只收 {expected} 個參數，你卻硬塞了 {given} 個！數學不好就別亂塞啦～'
    if result := _parse.missing_args(text):
        name, count, args = result
        s_args = "、".join(f'"{arg}"' for arg in args)
        return f'雜魚～{name} 還少了 {count} 個參數：{s_args}～給東西都給不齊，大哥哥真不貼心～'
    return f"噗噗～型別都搞錯了？雜魚{heart()}～ {text}"

@register_exception("UnicodeDecodeError", lang=L)
def handle_unicode_decode_error(text):
    if result := _parse.unicode_decode(text):
        codec, byte, pos, reason = result
        return f'雜魚～"{codec}" 解碼器看不懂位置 {pos} 的 {byte} 喔～編碼都搞錯了吧？ {reason}'
    return "笨蛋～Unicode 解碼都搞不定，真是雜魚～"

@register_exception("UnicodeEncodeError", lang=L)
def handle_unicode_encode_error(text):
    if result := _parse.unicode_encode(text):
        codec, char, pos, reason = result
        return f'雜魚～"{codec}" 編碼器不喜歡位置 {pos} 的 "{char}" 喔～ {reason}'
    return "笨蛋～Unicode 編碼都搞不定，真沒用呢～"
