# 本檔案由 solomonjoeykao 於 2026-12 修改（繁體中文／日文雙語化），原作者：Stargazed-Dreamer，依 Apache License 2.0 授權。
import io
import sys
import threading
import unittest
#============================
from mesugaki import Mesugaki as _RealMesugaki
from mesugaki.data import exception_handler, SUPPORTED_LANGS, LANG_ZH_TW, LANG_JA, SUPPORTED_PERSONAS
from mesugaki.handlers import _rules

# 目前測試中的語言，由各測試類別的 setUp 設定
_current_lang = LANG_ZH_TW

class Mesugaki(_RealMesugaki):
    """測試用：確認最後拋出的就是預期的例外，而且每個例外都有台詞"""
    def __init__(self, exception=None):
        super().__init__(lang=_current_lang)
        self.s_onlyException = exception.__name__ if exception is not None else "undefined"
        self.l_seen = []
        self.stream = io.StringIO()

    def error(self, errorType, errorText, exc_type=None):
        handler, _ = self.resolve_handler(exc_type) if exc_type else (self.d_table.get(errorType), False)
        if handler is None:
            raise KeyError(f"[{self.lang}] 犯了 {errorType} 錯誤卻不告訴人家怎麼處理？聰…聰明？才怪，還是笨蛋啦～")
        string = super().error(errorType, errorText, exc_type)
        if not isinstance(string, str) or not string:
            raise AssertionError(f"[{self.lang}] {errorType} 的台詞是空的耶～笨蛋！")
        self.l_seen.append(errorType)
        return string

    def handle_output(self, exc_type, exc_value, l_traceback=None):
        super().handle_output(exc_type, exc_value, l_traceback)
        if self.l_seen[-1] != self.s_onlyException:
            raise KeyError(f"沒有犯 {self.s_onlyException} 錯誤？只是不小心犯下 {self.l_seen[-1]}？聰…聰明？才怪，還是笨蛋啦～")

def render(exc, lang=LANG_ZH_TW, **options):
    """把例外改寫成文字（不印出來），給測試檢查用"""
    m = _RealMesugaki(lang=lang)
    for k, v in options.items():
        setattr(m, k, v)
    m.stream = io.StringIO()
    m.handle_output(type(exc), exc)
    return m.stream.getvalue()

def raised(code, ns=None):
    """執行程式碼並回傳拋出的例外"""
    try:
        exec(code, ns if ns is not None else {})
    except BaseException as e:
        return e
    raise AssertionError(f"沒有拋出例外：{code!r}")

class TestTables(unittest.TestCase):
    def test_same_exceptions_in_every_language(self):
        tables = {lang: set(exception_handler.table(lang)) for lang in SUPPORTED_LANGS}
        self.assertEqual(tables[LANG_ZH_TW], tables[LANG_JA])

    def test_every_handler_returns_text(self):
        for lang in SUPPORTED_LANGS:
            for name, handler in exception_handler.table(lang).items():
                for sample in ("some text", "", "'quoted'"):
                    with self.subTest(lang=lang, exception=name, sample=sample):
                        result = handler(sample)
                        self.assertTrue(result is None or isinstance(result, str))

    def test_language_aliases(self):
        self.assertEqual(_RealMesugaki(lang="jp").lang, LANG_JA)
        self.assertEqual(_RealMesugaki(lang="zh-TW").lang, LANG_ZH_TW)
        with self.assertRaises(ValueError):
            _RealMesugaki(lang="fr")

# (程式碼, 預期命中的規則 id)：用真正的 Python 錯誤訊息測試解析規則
REAL_MESSAGES = [
    ("None.foo", "attr_none"),
    ("import os; os.foo", "attr_module"),
    ("int.foo", "attr_class"),
    ("'a'.foo", "attr_obj"),
    ("(1).real = 3", "attr_readonly"),
    ("undefined_name_xyz", "name"),
    ("def f():\n    x = x + 1\nf()", "unbound"),
    ("from os import foo", "import_name"),
    ("import not_a_module_xyz", "module"),
    ("{}['k']", "key"),
    ("{}[3]", "key"),
    ("'a'[5]", "index_range"),
    ("[][0]", "index_range"),
    ("[].pop()", "index_pop_empty"),
    ("[1].pop(5)", "index_pop"),
    ("def f(a): pass\nf(1, 2)", "type_too_many"),
    ("def f(a, b=1): pass\nf(1, 2, 3)", "type_range"),
    ("def f(a, b): pass\nf()", "type_missing"),
    ("def f(a): pass\nf()", "type_missing"),
    ("def f(*, a): pass\nf()", "type_missing"),
    ("def f(a): pass\nf(a=1, b=2)", "type_unexpected_kw"),
    ("def f(a): pass\nf(1, a=2)", "type_multiple"),
    ("object(1)", "type_no_args"),
    ("'a' + 1", "type_concat"),
    ("1 + 'a'", "type_operand"),
    ("-'a'", "type_unary"),
    ("1 < 'a'", "type_compare"),
    ("x = 1\nx()", "type_not_callable"),
    ("x = None\nx[0]", "type_not_subscriptable"),
    ("for _ in 1: pass", "type_not_iterable"),
    ("a, b = 1", "type_not_iterable"),
    ("len(1)", "type_no_len"),
    ("{[]: 1}", "type_unhashable"),
    ("'a'[0] = 'b'", "type_item_assign"),
    ("range(1.5)", "type_not_int"),
    ("x = [1]\nx['a']", "type_indices"),
    ("[1] * 1.5", "type_seq_mul"),
    ("import abc\nclass A(abc.ABC):\n    @abc.abstractmethod\n    def f(self): pass\nA()", "type_abstract"),
    ("format(None, '.2f')", "type_format"),
    ("''.join([1])", "type_join"),
    ("int('abc')", "val_int"),
    ("float('x')", "val_float"),
    ("a, b = 1, 2, 3", "val_unpack_many"),
    ("a, b, c = 1, 2", "val_unpack_few"),
    ("import math; math.sqrt(-1)", "val_math"),
    ("[].remove(1)", "val_not_in_list"),
    ("'a'.index('b')", "val_substring"),
    ("max([])", "val_empty"),
    ("import datetime; datetime.datetime.strptime('x', '%Y')", "val_strptime"),
    ("import io; f = io.StringIO(); f.close(); f.read()", "val_closed_file"),
    ("import math; math.exp(1000)", "overflow_float"),
    ("open('/nonexistent_dir_xyz/x')", "path_not_found"),
    ("b'\\xff'.decode('utf-8')", "decode"),
    ("'\\ud800'.encode('utf-8')", "encode"),
    ("import json; json.loads('{')", "json"),
    ("import subprocess, sys; subprocess.run([sys.executable, '-c', 'raise SystemExit(2)'], check=True)", "subprocess"),
    ("assert False, 'boom'", "assert_msg"),
    # SyntaxError 家族
    ("compile('f(', 's', 'exec')", "syn_never_closed", (3, 10)),
    ("compile('x = )', 's', 'exec')", "syn_unmatched"),
    ("compile('x = (1, 2]', 's', 'exec')", "syn_mismatch"),
    ("compile(\"'abc\", 's', 'exec')", "syn_unterminated"),
    ("compile('if True\\n  pass', 's', 'exec')", "syn_colon", (3, 10)),
    ("compile(\"print 'a'\", 's', 'exec')", "syn_print"),
    ("compile('f(a b)', 's', 'exec')", "syn_comma", (3, 10)),
    ("compile('if x = 1: pass', 's', 'exec')", "syn_eq", (3, 10)),
    ("compile('return 1', 's', 'exec')", "syn_outside_func"),
    ("compile('break', 's', 'exec')", "syn_outside_loop"),
    ("compile('x = 1，2', 's', 'exec')", "syn_invalid_char"),
    ("compile('1abc', 's', 'exec')", "syn_decimal", (3, 10)),
    ("compile('def f():\\npass', 's', 'exec')", "ind_expected_after", (3, 10)),
    ("compile('  x = 1', 's', 'exec')", "ind_unexpected"),
    ("compile('if 1:\\n    a\\n  b', 's', 'exec')", "ind_unindent"),
]

class TestRealMessages(unittest.TestCase):
    def test_rules_match_real_python_messages(self):
        for code, expected, *min_version in REAL_MESSAGES:
            if min_version and sys.version_info < min_version[0]:
                continue   # 舊版 Python 的訊息比較簡略，交給預設台詞
            with self.subTest(code=code):
                exc = raised(code)
                name = type(exc).__name__
                text = exc.msg if isinstance(exc, SyntaxError) else str(exc)
                core, _, _ = _rules.split_suggestion(_rules.clean(name, text))
                rid, groups = _rules.match(name, core)
                self.assertEqual(rid, expected, f"{name}: {text}")
                for lang in SUPPORTED_LANGS:
                    out = exception_handler.table(lang)[name](text)
                    for key, value in groups.items():
                        if key in ("reason", "msg") or not value:
                            continue
                        if True:
                            self.assertIn(value, out, f"[{lang}] {out}")

    def test_every_rule_is_covered(self):
        covered = {item[1] for item in REAL_MESSAGES}
        # 這些規則難以在測試裡穩定觸發（依版本／平台／網路而定），改用固定訊息測
        manual = {
            "attr_nosetter": ("AttributeError", "property 'x' of 'A' object has no setter"),
            "name_free": ("NameError", "cannot access free variable 'x' where it is not associated with a value in enclosing scope"),
            "import_circular": ("ImportError", "cannot import name 'a' from partially initialized module 'm' (most likely due to a circular import) (/x/m.py)"),
            "import_relative": ("ImportError", "attempted relative import with no known parent package"),
            "type_item_delete": ("TypeError", "'str' object doesn't support item deletion"),
            "type_arg_must": ("TypeError", "int() argument must be a string, a bytes-like object or a real number, not 'list'"),
            "val_int_base": ("ValueError", "int() base must be >= 2 and <= 36, or 0"),
            "path_exists": ("FileExistsError", "[Errno 17] File exists: '/tmp'"),
            "path_permission": ("PermissionError", "[Errno 13] Permission denied: '/root/x'"),
            "path_is_dir": ("IsADirectoryError", "[Errno 21] Is a directory: '/tmp'"),
            "path_not_dir": ("NotADirectoryError", "[Errno 20] Not a directory: '/etc/hosts/x'"),
            "syn_fstring": ("SyntaxError", "f-string: expecting '}'"),
            "syn_eof": ("SyntaxError", "unexpected EOF while parsing"),
            "ind_expected": ("IndentationError", "expected an indented block"),
            "subprocess_timeout": ("TimeoutExpired", "Command '['sleep', '9']' timed out after 1.0 seconds"),
            "http_404": ("HTTPError", "HTTP Error 404: Not Found"),
            "http_auth": ("HTTPError", "403 Client Error: Forbidden for url: https://example.com"),
            "http_5xx": ("HTTPError", "HTTP Error 503: Service Unavailable"),
            "http": ("HTTPError", "HTTP Error 418: I'm a teapot"),
            "overflow_float": ("OverflowError", "int too large to convert to float"),
        }
        for rid, (name, text) in manual.items():
            with self.subTest(rule=rid):
                self.assertEqual(_rules.match(name, _rules.clean(name, text))[0], rid)
        all_rules = {rid for _, rid, _ in _rules.RULES}
        self.assertEqual(all_rules - covered - set(manual), set())

    def test_suggestions(self):
        out = exception_handler.table(LANG_ZH_TW)["NameError"]("name 'pirnt' is not defined. Did you mean: 'print'?")
        self.assertIn("pirnt", out)
        self.assertIn("'print'", out)
        out = exception_handler.table(LANG_JA)["NameError"]("name 'sys' is not defined. Did you forget to import 'sys'?")
        self.assertIn("import sys", out)
        out = exception_handler.table(LANG_JA)["AttributeError"]("'str' object has no attribute 'uper'. Did you mean: 'upper'?")
        self.assertIn("'upper'", out)

class TestRendering(unittest.TestCase):
    """檢查整段輸出：連鎖錯誤、多行訊息、群組、自訂例外、SyntaxError、notes"""

    def assertNoRawExceptionLine(self, out, *names):
        for name in names:
            self.assertNotIn(f"\n{name}: ", "\n" + out)

    def test_chained_cause(self):
        exc = raised("try:\n    1/0\nexcept ZeroDivisionError as e:\n    raise ValueError('bad') from e")
        for lang in SUPPORTED_LANGS:
            out = render(exc, lang)
            self.assertNoRawExceptionLine(out, "ZeroDivisionError", "ValueError")
            self.assertNotIn("The above exception", out)
            self.assertNotIn("Traceback (most recent call last)", out)
            self.assertIn("↑", out)

    def test_chained_context(self):
        exc = raised("try:\n    1/0\nexcept ZeroDivisionError:\n    int('x')")
        out = render(exc)
        self.assertNotIn("During handling", out)
        self.assertIn("處理上面那個錯誤的時候", out)

    def test_suppressed_context(self):
        exc = raised("try:\n    1/0\nexcept ZeroDivisionError:\n    raise ValueError('x') from None")
        self.assertNotIn("↑", render(exc))

    def test_multiline_message(self):
        out = render(RuntimeError("line one\nline two"))
        self.assertNotIn("RuntimeError: line one", out)
        self.assertIn("line one\nline two", out)

    def test_notes(self):
        if sys.version_info < (3, 11):
            self.skipTest("add_note 需要 Python 3.11+")
        e = ValueError("x")
        e.add_note("這是一則 note")
        self.assertIn("這是一則 note", render(e))

    def test_exception_group(self):
        if sys.version_info < (3, 11):
            self.skipTest("ExceptionGroup 需要 Python 3.11+")
        exc = raised("raise ExceptionGroup('many', [ValueError('a'), TypeError('b')])")
        for lang in SUPPORTED_LANGS:
            out = render(exc, lang)
            self.assertNoRawExceptionLine(out, "ValueError", "TypeError", "ExceptionGroup")
            self.assertIn("1／2", out)
            self.assertIn("2／2", out)

    def test_custom_subclass_uses_parent(self):
        class MyError(KeyError):
            pass
        out = render(MyError("abc"))
        self.assertIn("〔MyError〕", out)
        self.assertIn("abc", out)
        self.assertNotIn("不認識", out)

    def test_syntax_error_location(self):
        exc = raised("compile('def f(:\\n    pass', 'bad.py', 'exec')")
        out = render(exc)
        self.assertNotIn('File "bad.py", line 1\n', out)
        self.assertIn('"bad.py" 的第 1 行', out)
        self.assertNotIn("(bad.py, line 1)", out)

    def test_original_location_hint(self):
        out = render(raised("1/0"), use_original_location_hint=True)
        self.assertIn('File "<string>", line 1, in <module>', out)
        self.assertIn("ZeroDivisionError: division by zero", out)

    def test_output_goes_to_stderr(self):
        old = sys.stderr
        sys.stderr = io.StringIO()
        try:
            _RealMesugaki().handle_output(ZeroDivisionError, raised("1/0"))
            self.assertIn("除", sys.stderr.getvalue())
        finally:
            sys.stderr = old

    def test_did_you_mean_from_traceback(self):
        if sys.version_info < (3, 10):
            self.skipTest("Did you mean 需要 Python 3.10+")
        out = render(raised("def f():\n    pirnt(1)\nf()", {}))
        self.assertIn("pirnt", out)
        self.assertIn("'print'", out)
        out = render(raised("'a'.uper()"), LANG_JA)
        self.assertIn("'upper'", out)

class TestPersonas(unittest.TestCase):
    """角色（雌小鬼／大姊姊）與毒舌模式"""

    def test_every_variant_loaded(self):
        for name in ("mesugaki", "mesugaki_savage", "onee"):
            for lang in SUPPORTED_LANGS:
                with self.subTest(table=name, lang=lang):
                    self.assertTrue(exception_handler.table(lang, name))
                    self.assertIn("BaseException", exception_handler.table(lang, name))

    def test_aliases(self):
        self.assertEqual(_RealMesugaki(persona="お姉さん").persona, "onee")
        self.assertEqual(_RealMesugaki(persona="大姊姊").persona, "onee")
        self.assertEqual(_RealMesugaki(persona="雌小鬼").persona, "mesugaki")
        with self.assertRaises(ValueError):
            _RealMesugaki(persona="nobody")

    def test_onee_voice_never_mixes_with_mesugaki(self):
        samples = ["1/0", "{}['k']", "None.foo", "int('x')", "import not_a_module_xyz", "b'\\xff'.decode('utf-8')",
                   "def f():\n    pirnt(1)\nf()", "'a'.uper()"]
        for code in samples:
            exc = raised(code)
            with self.subTest(code=code):
                zh = render(exc, LANG_ZH_TW, persona="onee")
                ja = render(exc, LANG_JA, persona="onee")
                self.assertIn("姊姊", zh)
                self.assertNotIn("雜魚", zh)
                self.assertNotIn("大哥哥", zh)
                self.assertNotIn("ざぁこ", ja)
                self.assertNotIn("おにーさん", ja)

    def test_savage_mode(self):
        exc = raised("1/0")
        self.assertIn("又炸了", render(exc, LANG_ZH_TW, savage=True))
        self.assertIn("また爆発", render(exc, LANG_JA, savage=True))
        self.assertNotIn("又炸了", render(exc, LANG_ZH_TW))

    def test_savage_keeps_tone_for_unlisted_exceptions(self):
        # BufferError 沒有毒舌專屬台詞 → 用毒舌版的通用台詞，不會跳回一般口吻
        for _ in range(10):   # 台詞有隨機，多跑幾次
            out = render(BufferError("buf"), LANG_ZH_TW, savage=True)
            self.assertNotIn("緩衝區都搞不定", out)   # 一般版的台詞
            self.assertIn("buf", out)

    def test_savage_uses_rule_templates(self):
        out = render(raised("None.foo"), LANG_JA, savage=True)
        self.assertIn('"foo"', out)
        self.assertIn("return", out)

    def test_onee_savage_falls_back_to_onee(self):
        out = render(raised("1/0"), LANG_ZH_TW, persona="onee", savage=True)
        self.assertIn("姊姊", out)

    def test_set_functions(self):
        import mesugaki
        try:
            mesugaki.set_persona("onee")
            mesugaki.set_savage(True)
            m = _RealMesugaki()
            self.assertEqual((m.persona, m.savage), ("onee", True))
        finally:
            mesugaki.set_persona("mesugaki")
            mesugaki.set_savage(False)

    def test_custom_exception_label_only_for_non_builtins(self):
        class MyError(Exception):
            pass
        self.assertIn("〔MyError〕", render(MyError("x"), persona="onee"))
        self.assertNotIn("〔", render(BufferError("x"), LANG_ZH_TW, savage=True))

    def test_no_innuendo_in_mesugaki_tables(self):
        """雌小鬼是年幼角色：她的台詞表（含毒舌版）永遠不能出現性暗示用語"""
        import inspect
        import mesugaki.locales
        import mesugaki.handlers.zh_tw, mesugaki.handlers.ja
        import mesugaki.handlers.savage_zh_tw, mesugaki.handlers.savage_ja
        banned = ["插", "色色", "舒服", "前戲", "身體", "上床", "獎勵", "懲罰",
                  "エッチ", "えっち", "気持ちい", "挿", "ご褒美", "お仕置き", "からだ"]
        sources = [inspect.getsource(m) for m in (
            mesugaki.handlers.zh_tw, mesugaki.handlers.ja,
            mesugaki.handlers.savage_zh_tw, mesugaki.handlers.savage_ja)]
        sources.append(repr(mesugaki.locales.MESSAGES))
        for src in sources:
            for word in banned:
                self.assertNotIn(word, src)

    def test_every_variant_formats_every_sample(self):
        """所有角色 × 語言 × 毒舌，對所有真實錯誤訊息都要能產生台詞（不能崩潰）"""
        excs = [raised(item[0]) for item in REAL_MESSAGES
                if len(item) < 3 or sys.version_info >= item[2]]
        excs += [raised("def f():\n    pirnt(1)\nf()"), raised("'a'.uper()"), raised("print(sys)")]
        for persona in SUPPORTED_PERSONAS:
            for savage in (False, True):
                for lang in SUPPORTED_LANGS:
                    m = _RealMesugaki(lang=lang, persona=persona, savage=savage)
                    for exc in excs:
                        with self.subTest(persona=persona, savage=savage, lang=lang, exc=repr(exc)):
                            # 直接呼叫台詞函式（不經過保護層），確保台詞本身沒有錯
                            for handler, _ in m.candidates(type(exc)):
                                text = exc.msg if isinstance(exc, SyntaxError) else m.message_text(exc)
                                result = handler(text)
                                self.assertTrue(result is None or isinstance(result, str))

class TestBehaviour(unittest.TestCase):
    def test_with_swallows_by_default(self):
        m = _RealMesugaki()
        m.stream = io.StringIO()
        with m:
            raise ValueError("x")
        self.assertIn("x", m.stream.getvalue())

    def test_reraise(self):
        m = _RealMesugaki(reraise=True)
        m.stream = io.StringIO()
        with self.assertRaises(ValueError) as ctx:
            with m:
                raise ValueError("x")
        from mesugaki.main import is_shown
        self.assertTrue(is_shown(ctx.exception))

    def test_reraise_nested_prints_once(self):
        inner = _RealMesugaki(reraise=True)
        outer = _RealMesugaki()
        inner.stream = io.StringIO()
        outer.stream = io.StringIO()
        with outer:
            with inner:
                1/0
        self.assertNotEqual(inner.stream.getvalue(), "")
        self.assertEqual(outer.stream.getvalue(), "")

    def test_thread_hook(self):
        import mesugaki
        old_err = sys.stderr
        sys.stderr = io.StringIO()
        try:
            mesugaki.alwaysMesugaki
            t = threading.Thread(target=lambda: 1/0, name="worker-1")
            t.start()
            t.join()
            out = sys.stderr.getvalue()
        finally:
            mesugaki.stopMesugaki
            sys.stderr = old_err
        self.assertIn("worker-1", out)
        self.assertNotIn("ZeroDivisionError: division by zero", out)

    def test_stop_restores_hooks(self):
        import mesugaki
        before = (sys.excepthook, threading.excepthook)
        mesugaki.alwaysMesugaki
        self.assertNotEqual(sys.excepthook, before[0])
        mesugaki.stopMesugaki
        self.assertEqual((sys.excepthook, threading.excepthook), before)

class _Cases:
    LANG = LANG_ZH_TW

    def setUp(self):
        global _current_lang
        _current_lang = self.LANG

    #example
    def test_Exception(self):
        with Mesugaki(Exception):
            raise Exception("example")
    
    def test_MemoryError(self):
        with Mesugaki(MemoryError):
            try:
                "a" * 10**9  # 嘗試分配大量記憶體
            except MemoryError:
                raise MemoryError("記憶體溢位測試")
    
    def test_AttributeError(self):
        with Mesugaki(AttributeError):
            "a".test

    def test_TypeError(self):
        #1
        with Mesugaki(TypeError):
            def a(aa):
                pass
            a(1,1)
        #2
        with Mesugaki(TypeError):
            def a(aa, bb):
                pass
            a()
    
    def test_ZeroDivisionError(self):
        with Mesugaki(ZeroDivisionError):
            1/0
    
    def test_BaseException(self):
        with Mesugaki(BaseException):
            raise BaseException("基礎異常測試")
    
    def test_SystemExit(self):
        with Mesugaki(SystemExit):
            raise SystemExit("系統退出測試")
    
    def test_KeyboardInterrupt(self):
        with Mesugaki(KeyboardInterrupt):
            raise KeyboardInterrupt("鍵盤中斷測試")
    
    def test_GeneratorExit(self):
        with Mesugaki(GeneratorExit):
            raise GeneratorExit("生成器退出測試")
    
    def test_StopIteration(self):
        with Mesugaki(StopIteration):
            # 產生器內部 raise StopIteration 會被轉成 RuntimeError（PEP 479），所以直接對空迭代器 next()
            next(iter([]))
    
    def test_StopAsyncIteration(self):
        with Mesugaki(StopAsyncIteration):
            raise StopAsyncIteration("非同步迭代器耗盡測試")
    
    def test_ArithmeticError(self):
        with Mesugaki(ArithmeticError):
            raise ArithmeticError("算術錯誤測試")
    
    def test_FloatingPointError(self):
        with Mesugaki(FloatingPointError):
            import math
            try:
                math.exp(1000)  # 可能導致浮點溢位
            except OverflowError:
                raise FloatingPointError("浮點錯誤測試")
    
    def test_OverflowError(self):
        with Mesugaki(OverflowError):
            10 ** 1000  # 大數溢位
    
    def test_AssertionError(self):
        with Mesugaki(AssertionError):
            assert False, "斷言失敗測試"
    
    def test_BufferError(self):
        with Mesugaki(BufferError):
            raise BufferError("緩衝區錯誤測試")
    
    def test_EOFError(self):
        with Mesugaki(EOFError):
            raise EOFError("檔案結束錯誤測試")
    
    def test_ImportError(self):
        with Mesugaki(ImportError):
            raise ImportError("匯入錯誤測試")
    
    def test_ModuleNotFoundError(self):
        with Mesugaki(ModuleNotFoundError):
            raise ModuleNotFoundError("模組未找到測試")
    
    def test_LookupError(self):
        with Mesugaki(LookupError):
            raise LookupError("查詢錯誤測試")
    
    def test_IndexError(self):
        with Mesugaki(IndexError):
            lst = [1, 2, 3]
            lst[10]
    
    def test_KeyError(self):
        with Mesugaki(KeyError):
            d = {"a": 1}
            d["b"]
    
    def test_NameError(self):
        with Mesugaki(NameError):
            undefined_variable
    
    def test_UnboundLocalError(self):
        with Mesugaki(UnboundLocalError):
            def test():
                x = x + 1
            test()
    
    def test_OSError(self):
        with Mesugaki(OSError):
            raise OSError("作業系統錯誤測試")
    
    def test_BlockingIOError(self):
        with Mesugaki(BlockingIOError):
            raise BlockingIOError("阻塞IO錯誤測試")
    
    def test_ChildProcessError(self):
        with Mesugaki(ChildProcessError):
            raise ChildProcessError("子程序錯誤測試")
    
    def test_ConnectionError(self):
        with Mesugaki(ConnectionError):
            raise ConnectionError("連線錯誤測試")
    
    def test_BrokenPipeError(self):
        with Mesugaki(BrokenPipeError):
            raise BrokenPipeError("管道破裂錯誤測試")
    
    def test_ConnectionAbortedError(self):
        with Mesugaki(ConnectionAbortedError):
            raise ConnectionAbortedError("連線中止錯誤測試")
    
    def test_ConnectionRefusedError(self):
        with Mesugaki(ConnectionRefusedError):
            raise ConnectionRefusedError("連線拒絕錯誤測試")
    
    def test_ConnectionResetError(self):
        with Mesugaki(ConnectionResetError):
            raise ConnectionResetError("連線重置錯誤測試")
    
    def test_FileExistsError(self):
        with Mesugaki(FileExistsError):
            raise FileExistsError("檔案存在錯誤測試")
    
    def test_FileNotFoundError(self):
        with Mesugaki(FileNotFoundError):
            raise FileNotFoundError("檔案未找到錯誤測試")
    
    def test_InterruptedError(self):
        with Mesugaki(InterruptedError):
            raise InterruptedError("中斷錯誤測試")
    
    def test_IsADirectoryError(self):
        with Mesugaki(IsADirectoryError):
            raise IsADirectoryError("目錄錯誤測試")
    
    def test_NotADirectoryError(self):
        with Mesugaki(NotADirectoryError):
            raise NotADirectoryError("非目錄錯誤測試")
    
    def test_PermissionError(self):
        with Mesugaki(PermissionError):
            raise PermissionError("許可權錯誤測試")
    
    def test_ProcessLookupError(self):
        with Mesugaki(ProcessLookupError):
            raise ProcessLookupError("程序查詢錯誤測試")
    
    def test_TimeoutError(self):
        with Mesugaki(TimeoutError):
            raise TimeoutError("超時錯誤測試")
    
    def test_ReferenceError(self):
        with Mesugaki(ReferenceError):
            import weakref
            class Test:
                pass
            obj = Test()
            weak_ref = weakref.ref(obj)
            del obj
            try:
                weak_ref()  # 嘗試訪問已垃圾回收的物件
            except ReferenceError:
                raise ReferenceError("引用錯誤測試")
    
    def test_RuntimeError(self):
        with Mesugaki(RuntimeError):
            raise RuntimeError("執行時錯誤測試")
    
    def test_NotImplementedError(self):
        with Mesugaki(NotImplementedError):
            raise NotImplementedError("未實現錯誤測試")
    
    def test_RecursionError(self):
        with Mesugaki(RecursionError):
            def recursive():
                recursive()
            recursive()
    
    def test_SyntaxError(self):
        with Mesugaki(SyntaxError):
            exec("def test(\n    pass")  # 故意的語法錯誤
    
    def test_IndentationError(self):
        with Mesugaki(IndentationError):
            exec("def test():\npass")  # 縮排錯誤
    
    def test_TabError(self):
        with Mesugaki(TabError):
            exec("if True:\n        x = 1\n\ty = 2")  # Tab 和空白混用
    
    def test_SystemError(self):
        with Mesugaki(SystemError):
            raise SystemError("系統錯誤測試")
    
    def test_ValueError(self):
        with Mesugaki(ValueError):
            int("abc")
    
    def test_UnicodeError(self):
        with Mesugaki(UnicodeError):
            raise UnicodeError("Unicode錯誤測試")
    
    def test_UnicodeDecodeError(self):
        with Mesugaki(UnicodeDecodeError):
            b'\xff\xfe'.decode('utf-8')
    
    def test_UnicodeEncodeError(self):
        with Mesugaki(UnicodeEncodeError):
            '\ud800'.encode('utf-8')
    
    def test_UnicodeTranslateError(self):
        with Mesugaki(UnicodeTranslateError):
            raise UnicodeTranslateError("Unicode轉碼錯誤測試", 0, 1, "測試")
    
    def test_Warning(self):
        with Mesugaki(Warning):
            import warnings
            warnings.warn("警告測試", Warning)
    
    def test_DeprecationWarning(self):
        with Mesugaki(DeprecationWarning):
            import warnings
            warnings.warn("棄用警告測試", DeprecationWarning)
    
    def test_PendingDeprecationWarning(self):
        with Mesugaki(PendingDeprecationWarning):
            import warnings
            warnings.warn("即將棄用警告測試", PendingDeprecationWarning)
    
    def test_RuntimeWarning(self):
        with Mesugaki(RuntimeWarning):
            import warnings
            warnings.warn("執行時警告測試", RuntimeWarning)
    
    def test_SyntaxWarning(self):
        with Mesugaki(SyntaxWarning):
            import warnings
            warnings.warn("語法警告測試", SyntaxWarning)
    
    def test_UserWarning(self):
        with Mesugaki(UserWarning):
            import warnings
            warnings.warn("使用者警告測試", UserWarning)
    
    def test_FutureWarning(self):
        with Mesugaki(FutureWarning):
            import warnings
            warnings.warn("未來警告測試", FutureWarning)
    
    def test_ImportWarning(self):
        with Mesugaki(ImportWarning):
            import warnings
            warnings.warn("匯入警告測試", ImportWarning)
    
    def test_UnicodeWarning(self):
        with Mesugaki(UnicodeWarning):
            import warnings
            warnings.warn("Unicode警告測試", UnicodeWarning)
    
    def test_BytesWarning(self):
        with Mesugaki(BytesWarning):
            import warnings
            warnings.warn("位元組警告測試", BytesWarning)
    
    def test_ResourceWarning(self):
        with Mesugaki(ResourceWarning):
            import warnings
            warnings.warn("資源警告測試", ResourceWarning)

class TestZhTW(_Cases, unittest.TestCase):
    LANG = LANG_ZH_TW

class TestJa(_Cases, unittest.TestCase):
    LANG = LANG_JA

if __name__ == '__main__':
    unittest.main()
