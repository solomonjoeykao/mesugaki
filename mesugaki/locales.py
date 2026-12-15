# 本檔案由 solomonjoeykao 於 2026-12 修改（繁體中文／日文雙語化），原作者：Stargazed-Dreamer，依 Apache License 2.0 授權。
'''介面文字（非例外訊息的部分），依語言區分

可用的佔位符：
  {h}            隨機愛心
  {h1} {h3}      指定愛心
  {file} {line} {func}   追蹤行資訊
  {type} {text}          例外類別與原始訊息
'''
from .data import LANG_ZH_TW, LANG_JA, heart

MESSAGES = {
    LANG_ZH_TW: {
        "enter": "雜～魚{h1}！讓人家看看大哥哥的 Python 寫得怎麼樣～",
        "exit_ok": "哼╯^╰ 也、也就勉勉強強會寫 Python 嘛{h3}～才不是在誇你呢！\n",
        "header": "噗噗～笨・蛋！連 Python 都能寫錯喔～？",
        "location": "才、才不會告訴你…是 \"{file}\" 的第 {line} 行，{func} 裡面出、出問題的啦",
        "unknown": "欸…人家才不是連這個錯誤都不認識呢！只是懶得理你而已～\n{type}: {text}",
        "fallback": "雜魚～這個錯誤是你偷偷塞進來的吧{h}？ {text}",
        "hint": "這樣都看不懂？真拿你沒辦法…給你看提示啦～ → {text}",
        "add_none": "笨・蛋！你都還沒決定要放什麼進來耶{h}～",
        "add_fail": "雜魚～還想偷偷放東西進來{h}？",
    },
    LANG_JA: {
        "enter": "ざぁ～こ{h1}！お兄さんのPython、ちょっと見てあげよっか～？",
        "exit_ok": "ふ、ふんっ…ま、まぁまぁじゃん{h3}～べ、別に褒めてないんだからねっ！\n",
        "header": "ぷーくすくす♡ ばっかじゃないの～？Pythonもまともに書けないんだ～",
        "location": "べ、別に教えてあげるわけじゃないけど… \"{file}\" の {line} 行目、{func} の中でやらかしてるよ～",
        "unknown": "は？こんなエラー知らな…じゃなくて！ 相手するのがめんどくさいだけだし～\n{type}: {text}",
        "fallback": "ざぁこ♡ このエラー、こっそり仕込んだでしょ{h}？ {text}",
        "hint": "これでもわかんないの～？しょーがないなぁ、ヒントあげる♡ → {text}",
        "add_none": "ばーか！まだ何入れるか決めてないじゃん{h}～",
        "add_fail": "ざぁこ♡ こっそり何か入れようとしたでしょ{h}～",
    },
}

def msg(lang, key, **kwargs):
    '''取出某語言的介面文字並套入參數'''
    kwargs.setdefault("h", heart())
    kwargs.setdefault("h1", heart(1))
    kwargs.setdefault("h3", heart(3))
    return MESSAGES[lang][key].format(**kwargs)
