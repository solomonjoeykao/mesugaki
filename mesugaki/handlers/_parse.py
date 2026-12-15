# 本檔案由 solomonjoeykao 於 2026-12 修改（繁體中文／日文雙語化），原作者：Stargazed-Dreamer，依 Apache License 2.0 授權。
'''從 Python 原始例外訊息中擷取資訊，讓各語言的處理函式共用

檔名以底線開頭，不會被自動載入成處理模組。
'''
import re

_attr = re.compile(r".*'(.*)' object has no attribute '(.*)'")
_module = re.compile(r"No module named '(.*)'")
_quoted = re.compile(r"'(.+)'")
_name = re.compile(r"name '(.*)' is not defined")
_unbound = re.compile(
    r"(?:local variable '(.*)' referenced before assignment"
    r"|cannot access local variable '(.*)' where it is not associated with a value)"
)
_path = re.compile(r".*'(.*)'")
_too_many = re.compile(r"(.+?) takes ([0-9]+) positional arguments? but ([0-9]+) (?:were|was) given")
_missing = re.compile(r"(.+?) missing ([0-9]+) required (?:positional|keyword-only) arguments?: (.*)")
_decode = re.compile(r"'(.*)' codec can't decode byte (0x[0-9a-f]+) in position ([0-9]+): (.*)")
_encode = re.compile(r"'(.*)' codec can't encode character '(.*)' in position ([0-9]+): (.*)")

def attribute(text):
    '''(物件類型, 屬性名) 或 None'''
    m = _attr.match(text)
    return m.groups() if m else None

def module(text):
    m = _module.match(text)
    return m.group(1) if m else None

def key(text):
    m = _quoted.search(text)
    if m:
        return m.group(1)
    return text or None

def name(text):
    m = _name.match(text)
    return m.group(1) if m else None

def unbound(text):
    m = _unbound.match(text)
    if not m:
        return None
    return m.group(1) or m.group(2)

def path(text):
    m = _path.search(text)
    return m.group(1) if m else None

def too_many_args(text):
    '''(函式名, 應有數量, 實給數量) 或 None'''
    m = _too_many.match(text)
    return m.groups() if m else None

def missing_args(text):
    '''(函式名, 缺少數量, [參數名...]) 或 None'''
    m = _missing.match(text)
    if not m:
        return None
    func, count, rest = m.groups()
    return func, count, re.findall(r"'([^']+)'", rest)

def unicode_decode(text):
    '''(編碼, 位元組, 位置, 原因) 或 None'''
    m = _decode.match(text)
    return m.groups() if m else None

def unicode_encode(text):
    '''(編碼, 字元, 位置, 原因) 或 None'''
    m = _encode.match(text)
    return m.groups() if m else None
