# 本檔案由 solomonjoeykao 於 2026-12 修改（繁體中文／日文雙語化），原作者：Stargazed-Dreamer，依 Apache License 2.0 授權。
import unittest
#============================
from mesugaki import Mesugaki
from mesugaki.data import exception_handler, SUPPORTED_LANGS, LANG_ZH_TW, LANG_JA

# 目前測試中的語言，由各測試類別的 setUp 設定
_current_lang = LANG_ZH_TW

class Mesugaki(Mesugaki):
    def __init__(self, exception=None):
        super().__init__(lang=_current_lang)
        if exception is not None:
            self.s_onlyException = exception.__name__
        else:
            self.s_onlyException = "undefined"

    def error(self, errorType, errorText):
        '''改寫例外訊息，並確認拋出的就是預期的例外'''
        if errorType != self.s_onlyException:
            raise KeyError(f"沒有犯 {self.s_onlyException} 錯誤？只是不小心犯下 {errorType}？聰…聰明？才怪，還是笨蛋啦～")
        elif errorType not in self.d_table:
            raise KeyError(f"[{self.lang}] 犯了 {self.s_onlyException} 錯誤卻不告訴人家怎麼處理？聰…聰明？才怪，還是笨蛋啦～")
        string = self.d_table[errorType](errorText)
        if not isinstance(string, str) or not string:
            raise AssertionError(f"[{self.lang}] {errorType} 的台詞是空的耶～笨蛋！")
        return string

#Mesugaki.use_original_location_hint = True

class TestTables(unittest.TestCase):
    def test_same_exceptions_in_every_language(self):
        tables = {lang: set(exception_handler.table(lang)) for lang in SUPPORTED_LANGS}
        self.assertEqual(tables[LANG_ZH_TW], tables[LANG_JA])

    def test_every_handler_returns_text(self):
        for lang in SUPPORTED_LANGS:
            for name, handler in exception_handler.table(lang).items():
                with self.subTest(lang=lang, exception=name):
                    result = handler("some text")
                    self.assertTrue(result is None or isinstance(result, str))

    def test_parsed_messages(self):
        from mesugaki.handlers import _parse
        self.assertEqual(_parse.unbound("cannot access local variable 'x' where it is not associated with a value"), "x")
        self.assertEqual(_parse.unbound("local variable 'y' referenced before assignment"), "y")
        self.assertEqual(_parse.missing_args("a() missing 1 required positional argument: 'aa'"), ("a()", "1", ["aa"]))
        self.assertEqual(_parse.missing_args("a() missing 2 required positional arguments: 'aa' and 'bb'"), ("a()", "2", ["aa", "bb"]))
        self.assertEqual(_parse.too_many_args("a() takes 1 positional argument but 2 were given"), ("a()", "1", "2"))

    def test_language_aliases(self):
        self.assertEqual(Mesugaki.__mro__[1](lang="jp").lang, LANG_JA)
        self.assertEqual(Mesugaki.__mro__[1](lang="zh-TW").lang, LANG_ZH_TW)
        with self.assertRaises(ValueError):
            Mesugaki.__mro__[1](lang="fr")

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
