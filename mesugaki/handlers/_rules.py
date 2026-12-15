# 本檔案由 solomonjoeykao 於 2026-12 新增，依 Apache License 2.0 授權。
'''錯誤訊息解析規則（所有語言共用）

每條規則 = (例外名稱, 規則 id, 正規表示式)。
正規表示式的具名群組會成為模板參數，例如 (?P<attr>...) → 模板裡的 {attr}。
同一個例外的規則依序比對（用 search），第一條命中的就用它；各語言在 TEMPLATES 裡提供規則 id 對應的台詞。

檔名以底線開頭，不會被自動載入成處理模組。
'''
import random
import re

from mesugaki.data import exception_handler, heart

Q = r"'(?P<{}>[^']*)'"   # 單引號包住的名稱

def _q(name):
    return Q.format(name)

RULES = [
    # ---------- AttributeError ----------
    ("AttributeError", "attr_none", r"'NoneType' object has no attribute " + _q("attr")),
    ("AttributeError", "attr_module", r"module " + _q("module") + r" has no attribute " + _q("attr")),
    ("AttributeError", "attr_class", r"type object " + _q("type") + r" has no attribute " + _q("attr")),
    ("AttributeError", "attr_readonly", r"(?:attribute " + _q("attr") + r" of " + _q("type") + r" objects is not writable"
                                         r"|" + r"'(?P<type2>[^']*)' object attribute '(?P<attr2>[^']*)' is read-only)"),
    ("AttributeError", "attr_nosetter", r"property " + _q("attr") + r" of " + _q("type") + r" object has no setter"),
    ("AttributeError", "attr_obj", r"" + _q("type") + r" object has no attribute " + _q("attr")),
    # ---------- NameError / UnboundLocalError ----------
    ("NameError", "name_free", r"cannot access free variable " + _q("name")),
    ("NameError", "name", r"name " + _q("name") + r" is not defined"),
    ("UnboundLocalError", "unbound", r"(?:local variable " + _q("name") + r" referenced before assignment"
                                      r"|cannot access local variable '(?P<name2>[^']*)')"),
    # ---------- Import ----------
    ("ImportError", "import_circular", r"cannot import name " + _q("name") + r" from partially initialized module " + _q("module")),
    ("ImportError", "import_name", r"cannot import name " + _q("name") + r" from " + _q("module")),
    ("ImportError", "import_relative", r"attempted relative import"),
    ("ModuleNotFoundError", "module", r"No module named " + _q("module")),
    # ---------- Lookup ----------
    ("KeyError", "key", r"^'(?P<key>.*)'$|^(?P<key2>.+)$"),
    ("IndexError", "index_pop_empty", r"pop from empty (?P<type>\w+)"),
    ("IndexError", "index_pop", r"pop index out of range"),
    ("IndexError", "index_range", r"(?P<type>list|tuple|string|str|range object|bytes|bytearray|deque|array) (?:assignment )?index out of range"),
    # ---------- TypeError ----------
    ("TypeError", "type_too_many", r"(?P<func>\S+) takes (?P<expected>\d+) positional arguments? but (?P<given>\d+) (?:were|was) given"),
    ("TypeError", "type_range", r"(?P<func>\S+) takes from (?P<min>\d+) to (?P<max>\d+) positional arguments but (?P<given>\d+) (?:were|was) given"),
    ("TypeError", "type_missing", r"(?P<func>\S+) missing (?P<count>\d+) required (?:positional|keyword-only) arguments?: (?P<args>.+)"),
    ("TypeError", "type_unexpected_kw", r"(?P<func>\S+) got an unexpected keyword argument " + _q("arg")),
    ("TypeError", "type_multiple", r"(?P<func>\S+) got multiple values for (?:keyword )?argument " + _q("arg")),
    ("TypeError", "type_no_args", r"(?P<func>\S+) takes no arguments"),
    ("TypeError", "type_concat", r"can only concatenate (?P<left>\w+) \(not \"(?P<right>\w+)\"\) to \w+"),
    ("TypeError", "type_operand", r"unsupported operand type\(s\) for (?P<op>.+?): " + _q("left") + r" and " + _q("right")),
    ("TypeError", "type_unary", r"bad operand type for unary (?P<op>.+?): " + _q("type")),
    ("TypeError", "type_compare", r"'(?P<op>[<>=!]+)' not supported between instances of " + _q("left") + r" and " + _q("right")),
    ("TypeError", "type_not_callable", _q("type") + r" object is not callable"),
    ("TypeError", "type_not_subscriptable", _q("type") + r" object is not subscriptable"),
    ("TypeError", "type_not_iterable", r"(?:" + _q("type") + r" object is not iterable|cannot unpack non-iterable (?P<type2>\S+) object)"),
    ("TypeError", "type_no_len", r"object of type " + _q("type") + r" has no len\(\)"),
    ("TypeError", "type_unhashable", r"unhashable type: " + _q("type")),
    ("TypeError", "type_item_assign", _q("type") + r" object does not support item assignment"),
    ("TypeError", "type_item_delete", _q("type") + r" object doesn't support item deletion"),
    ("TypeError", "type_not_int", _q("type") + r" object cannot be interpreted as an integer"),
    ("TypeError", "type_indices", r"(?P<type>\w+) indices must be integers(?: or slices)?, not '?(?P<got>\w+)'?"),
    ("TypeError", "type_seq_mul", r"can't multiply sequence by non-int of type " + _q("type")),
    ("TypeError", "type_abstract", r"Can't instantiate abstract class (?P<cls>\w+)"),
    ("TypeError", "type_format", r"unsupported format string passed to (?P<type>\w+)\.__format__"),
    ("TypeError", "type_join", r"sequence item (?P<index>\d+): expected str instance, (?P<got>\w+) found"),
    ("TypeError", "type_arg_must", r"(?P<func>\S+) argument must be (?P<expected>.+), not '?(?P<got>[^']+)'?$"),
    # ---------- ValueError ----------
    ("ValueError", "val_int", r"invalid literal for int\(\) with base (?P<base>\d+): (?P<value>.+)"),
    ("ValueError", "val_float", r"could not convert string to float: (?P<value>.+)"),
    ("ValueError", "val_unpack_many", r"too many values to unpack \(expected (?P<expected>\d+)"),
    ("ValueError", "val_unpack_few", r"not enough values to unpack \(expected (?P<expected>\d+), got (?P<got>\d+)\)"),
    ("ValueError", "val_math", r"math domain error|expected a (?:nonnegative|positive) input"),
    ("ValueError", "val_not_in_list", r"x not in list|is not in list"),
    ("ValueError", "val_substring", r"substring not found"),
    ("ValueError", "val_empty", r"(?P<func>max|min)\(\) (?:arg is an empty sequence|iterable argument is empty)"),
    ("ValueError", "val_strptime", r"time data (?P<value>.+) does not match format (?P<fmt>.+)"),
    ("ValueError", "val_closed_file", r"I/O operation on closed file"),
    ("ValueError", "val_int_base", r"int\(\) base must be"),
    # ---------- 算術 ----------
    ("OverflowError", "overflow_float", r"math range error|Result too large|too large to convert to float"),
    # ---------- 檔案系統 ----------
    ("FileNotFoundError", "path_not_found", r"(?:\[Errno \d+\] [^:]*: )?'(?P<path>[^']*)'"),
    ("FileExistsError", "path_exists", r"(?:\[Errno \d+\] [^:]*: )?'(?P<path>[^']*)'"),
    ("PermissionError", "path_permission", r"(?:\[Errno \d+\] [^:]*: )?'(?P<path>[^']*)'"),
    ("IsADirectoryError", "path_is_dir", r"(?:\[Errno \d+\] [^:]*: )?'(?P<path>[^']*)'"),
    ("NotADirectoryError", "path_not_dir", r"(?:\[Errno \d+\] [^:]*: )?'(?P<path>[^']*)'"),
    # ---------- Unicode ----------
    ("UnicodeDecodeError", "decode", _q("codec") + r" codec can't decode byte (?P<byte>0x[0-9a-f]+) in position (?P<pos>\d+): (?P<reason>.*)"),
    ("UnicodeEncodeError", "encode", _q("codec") + r" codec can't encode characters? '?(?P<char>[^']*)'? in position (?P<pos>[\d-]+): (?P<reason>.*)"),
    # ---------- SyntaxError 家族 ----------
    ("SyntaxError", "syn_never_closed", r"'(?P<char>.)' was never closed"),
    ("SyntaxError", "syn_unmatched", r"unmatched '(?P<char>.)'"),
    ("SyntaxError", "syn_mismatch", r"closing parenthesis '(?P<close>.)' does not match opening parenthesis '(?P<open>.)'"),
    ("SyntaxError", "syn_unterminated", r"unterminated (?:triple-quoted )?string literal|EOL while scanning string literal|EOF while scanning triple-quoted"),
    ("SyntaxError", "syn_colon", r"expected ':'"),
    ("SyntaxError", "syn_print", r"Missing parentheses in call to 'print'"),
    ("SyntaxError", "syn_comma", r"Perhaps you forgot a comma"),
    ("SyntaxError", "syn_eq", r"Maybe you meant '==' "),
    ("SyntaxError", "syn_outside_func", r"'(?P<kw>return|yield|await)' outside"),
    ("SyntaxError", "syn_outside_loop", r"'(?P<kw>break|continue)' (?:outside loop|not properly in loop)"),
    ("SyntaxError", "syn_invalid_char", r"invalid (?:non-printable )?character '?(?P<char>.)'? \(U\+(?P<code>[0-9A-Fa-f]+)\)"),
    ("SyntaxError", "syn_decimal", r"invalid (?:decimal|hexadecimal|octal|binary) literal"),
    ("SyntaxError", "syn_fstring", r"f-string: (?P<detail>.+)"),
    ("SyntaxError", "syn_eof", r"unexpected EOF while parsing|incomplete input"),
    ("IndentationError", "ind_expected_after", r"expected an indented block after (?P<what>.+?) on line (?P<line>\d+)"),
    ("IndentationError", "ind_expected", r"expected an indented block"),
    ("IndentationError", "ind_unexpected", r"unexpected indent"),
    ("IndentationError", "ind_unindent", r"unindent does not match any outer indentation level"),
    # ---------- 斷言 ----------
    ("AssertionError", "assert_msg", r"^(?P<msg>.+)$"),
    # ---------- 常見標準函式庫／第三方 ----------
    ("JSONDecodeError", "json", r"(?P<msg>.+?): line (?P<line>\d+) column (?P<col>\d+)"),
    ("CalledProcessError", "subprocess", r"Command (?P<cmd>.+) returned non-zero exit status (?P<code>-?\d+)"),
    ("TimeoutExpired", "subprocess_timeout", r"Command (?P<cmd>.+) timed out after (?P<sec>[\d.]+) seconds"),
    ("HTTPError", "http_404", r"(?:HTTP Error |^)404\b"),
    ("HTTPError", "http_auth", r"(?:HTTP Error |^)40[13]\b"),
    ("HTTPError", "http_5xx", r"(?:HTTP Error |^)5\d\d\b"),
    ("HTTPError", "http", r"(?:HTTP Error |^)(?P<code>\d{3})\b"),
]

_COMPILED = {}
for _exc, _rid, _pattern in RULES:
    _COMPILED.setdefault(_exc, []).append((_rid, re.compile(_pattern)))

# 「你是不是想打 xxx？」之類的建議
_suggest = re.compile(r"\.? ?Did you mean:? '?(?P<name>[^'?]+)'?\?")
_forgot_import = re.compile(r"\.? ?Did you forget to import '(?P<name>[^']+)'\?")
# SyntaxError 的 str() 會在最後加上 " (檔名, line N)"
_syntax_location = re.compile(r" \([^()]*, line \d+\)$")
# ImportError 結尾的模組路徑 " (/path/to/x.py)"
_trailing_path = re.compile(r" \((?:/|[A-Za-z]:\\|unknown location)[^()]*\)$")

def split_suggestion(text):
    '''把訊息拆成 (本體, 建議種類, 建議名稱)'''
    for kind, pattern in (("suggest", _suggest), ("suggest_import", _forgot_import)):
        m = pattern.search(text)
        if m:
            return (text[:m.start()] + text[m.end():]).strip(), kind, m.group("name")
    return text, None, None

def clean(exc_name, text):
    text = _syntax_location.sub("", text)
    if exc_name in ("ImportError", "ModuleNotFoundError"):
        text = _trailing_path.sub("", text)
    return text

def _format_args(raw):
    names = re.findall(r"'([^']+)'", raw)
    return "、".join(f'"{n}"' for n in names) if names else raw

def match(exc_name, text):
    '''回傳 (規則 id, 參數 dict)；沒命中則 (None, {})'''
    for rid, pattern in _COMPILED.get(exc_name, ()):
        m = pattern.search(text)
        if m:
            groups = {}
            for k, v in m.groupdict().items():
                base = k.rstrip("0123456789")   # type2 → type（同一規則的替代寫法）
                if v is not None or base not in groups:
                    groups[base] = v or groups.get(base) or ""
            if "args" in groups:
                groups["args"] = _format_args(groups["args"])
            return rid, groups
    return None, {}

def _pick(template):
    return random.choice(template) if isinstance(template, (list, tuple)) else template

def build(lang, simple, templates, suggestions, persona="mesugaki", complete=True):
    '''依規則表＋各語言模板，登錄某語言的所有處理函式

    simple:      {例外名稱: 固定台詞（規則都沒命中時使用）}
    templates:   {規則 id: 台詞模板}
    suggestions: {"suggest": "...{name}...", "suggest_import": "...{name}..."}
    persona:     台詞表名稱，例如 "mesugaki"、"onee"、"mesugaki_savage"
    complete:    True 時要求每條規則都有模板；False 時沒有模板的規則改用該例外的 simple 台詞
    '''
    unknown = set(templates) - {rid for _, rid, _ in RULES}
    if unknown:
        raise KeyError(f"[{persona}/{lang}] 模板對應不到任何規則：{sorted(unknown)}")
    # 每個模板都試著套一次，打錯欄位名稱會在 import 時就發現
    for _exc, rid, pattern in RULES:
        if rid not in templates:
            continue
        fields = {k.rstrip("0123456789"): "x" for k in re.compile(pattern).groupindex}
        for template in (templates[rid] if isinstance(templates[rid], (list, tuple)) else [templates[rid]]):
            try:
                template.format(text="x", h="x", **fields)
            except (KeyError, IndexError) as e:
                raise KeyError(f"[{persona}/{lang}] 規則 {rid} 的模板用了不存在的欄位 {e}：{template}") from None
    for kind in ("suggest", "suggest_import"):
        try:
            suggestions[kind].format(name="x", h="x")
        except (KeyError, IndexError) as e:
            raise KeyError(f"[{persona}/{lang}] 建議台詞 {kind} 用了不存在的欄位 {e}") from None
    missing = {rid for _, rid, _ in RULES} - set(templates)
    if complete and missing:
        raise KeyError(f"[{persona}/{lang}] 規則缺少台詞模板：{sorted(missing)}")

    def make(exc_name, fallback):
        def handler(text):
            core, kind, suggested = split_suggestion(clean(exc_name, text))
            rid, groups = match(exc_name, core)
            if rid is not None and rid in templates:
                result = _pick(templates[rid]).format(text=core, h=heart(), **groups)
            elif fallback is not None:
                result = _pick(fallback).format(text=core, h=heart())
            else:
                return None
            if kind:
                result += suggestions[kind].format(name=suggested, h=heart())
            return result
        return handler

    names = set(simple) | set(_COMPILED)
    if not complete:
        # 部分台詞表只登錄「有台詞」的例外，其他交給一般版
        names = set(simple) | {exc for exc, rid, _ in RULES if rid in templates}
    for exc_name in names:
        exception_handler.register(exc_name, make(exc_name, simple.get(exc_name)), lang, persona)
