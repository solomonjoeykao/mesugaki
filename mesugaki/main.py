#!/usr/bin/env python3
# -*- coding: UTF-8 -*-
# 本檔案由 solomonjoeykao 於 2026-12 修改（繁體中文／日文雙語化），原作者：Stargazed-Dreamer，依 Apache License 2.0 授權。
#============================
# 個人命名習慣：
# 非 callable 物件採小駝峰，有時會在名稱前用底線標註型別。如：s_a = "xxx"; i_a = 1
# callable 物件：函式用小駝峰、名稱較長以體現功能；類別用大駝峰、名稱較短代表大的功能分區
# 函式有時會在前面用底線區分屬於哪個功能區
#============================
import builtins
import re
import sys
from traceback import TracebackException, format_exception, format_exception_only, format_tb
#============================
from .data import (exception_handler, lang_from_env, normalize_lang, normalize_persona,
                   persona_from_env, savage_from_env, table_chain)
from .locales import msg
#============================
# 輸出行類型
mode_original = 0
mode_mesugaki = 1

# 已經顯示過台詞的例外會被標上這個屬性，避免重複顯示
SHOWN_ATTR = "__mesugaki_shown__"

_BaseExceptionGroup = getattr(builtins, "BaseExceptionGroup", None)   # Python 3.11+

def mark_shown(exc):
    try:
        setattr(exc, SHOWN_ATTR, True)
    except Exception:
        pass

def is_shown(exc):
    return bool(getattr(exc, SHOWN_ATTR, False))

#============================
# reraise 模式用：例外被重新拋出後，如果一路沒被接住，不要再印一次原始 traceback
_filter_installed = False

def _ensure_shown_filter():
    global _filter_installed
    if _filter_installed:
        return
    previous = sys.excepthook

    def _shown_filter(exc_type, exc_value, exc_tb):
        if is_shown(exc_value):
            return
        previous(exc_type, exc_value, exc_tb)

    sys.excepthook = _shown_filter
    _filter_installed = True

#============================

class Mesugaki:
    # 語言："zh_TW"（繁體中文，預設）或 "ja"（日文）；也可用環境變數 MESUGAKI_LANG 設定
    lang = lang_from_env()
    use_original_location_hint = False
    test_mode = False
    # 角色："mesugaki"（雌小鬼，預設）或 "onee"（成年大姊姊）；環境變數 MESUGAKI_PERSONA
    persona = persona_from_env()
    # 毒舌模式：嘴更賤；環境變數 MESUGAKI_SAVAGE=1
    savage = savage_from_env()
    # True：with 區塊印完台詞後照樣把例外拋出去（不吞掉）
    reraise = False
    # 錯誤報告輸出到哪裡（None 代表 sys.stderr）
    stream = None

    compile_fileLine = re.compile(r' *File "(.+)", line ([0-9]+), in (.+)')
    compile_fileLineNoFunc = re.compile(r' *File "(.+)", line ([0-9]+)$')

    def __init__(self, lang=None, reraise=None, persona=None, savage=None):
        self.lang = normalize_lang(lang if lang is not None else type(self).lang)
        self.persona = normalize_persona(persona if persona is not None else type(self).persona)
        self.savage = bool(savage if savage is not None else type(self).savage)
        if reraise is not None:
            self.reraise = reraise
        self.l_output = []

    @property
    def tables(self):
        """依優先順序排列的台詞表（毒舌版在前）"""
        return exception_handler.tables(self.lang, self.persona, self.savage)

    @property
    def d_table(self):
        """合併後的台詞表（優先的蓋掉後面的）"""
        merged = {}
        for table in reversed(self.tables):
            merged.update(table)
        return merged

    def msg(self, key, **kwargs):
        return msg(self.lang, key, chain=table_chain(self.persona, self.savage), **kwargs)

    #------------------------------------------------
    # with 用法

    def __enter__(self):
        '''進入 with 區塊時自動呼叫'''
        print(self.msg("enter"))
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        '''離開 with 區塊時自動呼叫'''
        if exc_type is None:
            print(self.msg("exit_ok"))
            return False
        if not is_shown(exc_val):
            l_traceback = format_exception(exc_type, exc_val, exc_tb)
            self.handle_output(exc_type, exc_val, l_traceback)
        if self.reraise:
            mark_shown(exc_val)
            _ensure_shown_filter()
            return False
        # 回傳 True 代表吞掉例外
        return True

    #------------------------------------------------
    # 輸出

    def handle_output(self, exc_type, exc_value, l_traceback=None):
        """共用輸出函式：把整個例外（含連鎖、群組）改寫後輸出"""
        if exc_value is None:
            exc_value = exc_type()
        self.add(self.msg("header"))
        self.render_chain(exc_value, "")
        self.format_output()
        if self.test_mode:
            if l_traceback is None:
                l_traceback = format_exception(exc_type, exc_value, exc_value.__traceback__)
            print("\nOriginal exception was:", file=self._stream())
            print("".join(l_traceback), file=self._stream())

    def render_chain(self, exc, indent):
        '''依時間順序輸出 __cause__／__context__ 串起來的所有例外'''
        chain = []
        seen = set()
        current, relation = exc, None
        while current is not None and id(current) not in seen:
            seen.add(id(current))
            chain.append((current, relation))
            if current.__cause__ is not None:
                current, relation = current.__cause__, "chain_cause"
            elif current.__context__ is not None and not current.__suppress_context__:
                current, relation = current.__context__, "chain_context"
            else:
                current = None
        for exc_item, relation in reversed(chain):
            self.render_one(exc_item, indent)
            if relation is not None:
                self.add("")
                self.add(indent + self.msg(relation))

    def render_one(self, exc, indent):
        '''輸出單一例外：堆疊、（SyntaxError 的）程式碼位置、改寫後的訊息、notes、子例外'''
        if exc.__traceback__ is not None:
            for chunk in format_tb(exc.__traceback__):
                self.render_lines(chunk, indent)
        message_text = self.message_text(exc)
        if isinstance(exc, SyntaxError):
            # SyntaxError 的程式碼位置在 format_exception_only 裡，最後一行才是訊息
            only = format_exception_only(type(exc), exc)
            body = []
            for chunk in only:
                body += chunk.rstrip("\n").split("\n")
            while body and not body[-1].startswith(" "):
                body.pop()
            self.render_lines("\n".join(body), indent)
            message_text = exc.msg if exc.msg is not None else message_text
        self.add_block(indent, self.error(type(exc).__name__, message_text, type(exc)))
        for note in getattr(exc, "__notes__", None) or ():
            self.add_block(indent, str(note))
        if _BaseExceptionGroup is not None and isinstance(exc, _BaseExceptionGroup):
            total = len(exc.exceptions)
            for i, sub in enumerate(exc.exceptions, 1):
                self.add(indent + self.msg("group_item", i=i, n=total))
                self.render_chain(sub, indent + "  │ ")

    @staticmethod
    def message_text(exc):
        '''取得例外訊息；NameError 等的「Did you mean」建議在 Python 3.12+ 只會出現在格式化結果裡'''
        text = str(exc)
        if isinstance(exc, (NameError, AttributeError, ImportError)):
            try:
                formatted = "".join(TracebackException(type(exc), exc, exc.__traceback__).format_exception_only())
            except Exception:
                return text
            prefix = type(exc).__name__ + ": "
            idx = formatted.find(prefix)
            if idx != -1:
                full = formatted[idx + len(prefix):].rstrip("\n")
                if full.startswith(text) and "Did you" in full[len(text):]:
                    return full
        return text

    def render_lines(self, chunk, indent):
        '''輸出一段堆疊文字，把 File 行換成雌小鬼口吻'''
        for line in chunk.rstrip("\n").split("\n"):
            if line == "":
                continue
            result = self.compile_fileLine.match(line)
            result_nofunc = None if result else self.compile_fileLineNoFunc.match(line)
            if self.use_original_location_hint and (result or result_nofunc):
                self.add(indent + line, mode_original)
            elif result:
                file, lineno, func = result.groups()
                self.add(indent + self.msg("location", file=file, line=lineno, func=func))
            elif result_nofunc:
                file, lineno = result_nofunc.groups()
                self.add(indent + self.msg("location_nofunc", file=file, line=lineno))
            else:
                self.add(indent + line)

    def add_block(self, indent, text):
        for line in str(text).split("\n"):
            self.add(indent + line)

    def candidates(self, exc_type=None, errorType=None):
        '''依優先順序列出處理函式：(函式, 是否來自父類別)

        先把同一張台詞表的類別繼承鏈查完，再換下一張；
        所以毒舌版沒寫到的錯誤會用毒舌版的通用台詞，不會突然跳回一般口吻。
        '''
        names = [cls.__name__ for cls in (getattr(exc_type, "__mro__", None) or ())] or [errorType]
        for table in self.tables:
            for i, name in enumerate(names):
                if name in table:
                    yield table[name], i > 0

    def resolve_handler(self, exc_type):
        '''沿著類別繼承鏈找處理函式；回傳 (函式, 是否來自父類別)'''
        return next(self.candidates(exc_type), (None, False))

    def error(self, errorType, errorText, exc_type=None):
        '''改寫例外訊息'''
        string, found = None, False
        for handler, from_parent in self.candidates(exc_type, errorType):
            found = True
            try:
                string = handler(errorText)
            except Exception:
                # 台詞本身出錯時不能讓錯誤報告跟著壞掉，換下一個候選
                string = None
                continue
            if string is not None:
                # 自訂例外（非內建）借用父類別台詞時，標上它自己的名字
                if from_parent and getattr(exc_type, "__module__", "builtins") != "builtins":
                    string = f"〔{errorType}〕" + string
                break
        if string is None:
            string = self.msg("fallback" if found else "unknown", type=errorType, text=errorText)
        if self.use_original_location_hint:
            # 需要顯示原文
            string += "\n" + self.msg("hint", text=f"{errorType}: {errorText}")
        return string

    def _stream(self):
        return self.stream if self.stream is not None else sys.stderr

    def format_output(self):
        stream = self._stream()
        if stream is not sys.stdout:
            try:
                sys.stdout.flush()   # 先把 stdout 的內容送出去，避免和錯誤訊息的順序錯亂
            except Exception:
                pass
        for content, mode in self.l_output:
            print(content, file=stream)
        self.l_output = []

    def add(self, string=None, mode=mode_mesugaki):
        '''在輸出中加入一行'''
        if string is None:
            print(self.msg("add_none"))
            return
        try:
            # 核心就這一行
            self.l_output.append((string, mode))
        except AttributeError:
            print(self.msg("add_fail"))

if __name__ == '__main__':
    with Mesugaki():
        raise Exception("Just testing")
