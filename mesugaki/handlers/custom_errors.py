# 本檔案由 solomonjoeykao 於 2026-12 修改（繁體中文／日文雙語化），原作者：Stargazed-Dreamer，依 Apache License 2.0 授權。
'''自訂覆寫範例：這個檔案最後載入，會蓋掉 zh_tw.py / ja.py 中的同名處理函式'''
from mesugaki.data import register_exception, LANG_ZH_TW, LANG_JA

@register_exception("ConnectionError", lang=LANG_ZH_TW)
def handle_connection_error_zh(text):
    return "雜魚～連網路都連不上！人家才不幫你修呢～"

@register_exception("ConnectionError", lang=LANG_JA)
def handle_connection_error_ja(text):
    return "ざぁこ♡ ネットにも繋がらないの～？直してあげないよ～だ"

@register_exception("TimeoutError", lang=LANG_ZH_TW)
def handle_timeout_error_zh(text):
    return "笨蛋！等這麼久，蝸牛都比你快！"

@register_exception("TimeoutError", lang=LANG_JA)
def handle_timeout_error_ja(text):
    return "ばーか♡ 待たせすぎ！カタツムリの方がまだ速いよ～"
