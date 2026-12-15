#!/usr/bin/env python3
# -*- coding: UTF-8 -*-
# 本檔案由 solomonjoeykao 於 2026-12 修改（繁體中文／日文雙語化），原作者：Stargazed-Dreamer，依 Apache License 2.0 授權。
#============================
# 個人命名習慣：
# 非 callable 物件採小駝峰，有時會在名稱前用底線標註型別。如：s_a = "xxx"; i_a = 1
# callable 物件：函式用小駝峰、名稱較長以體現功能；類別用大駝峰、名稱較短代表大的功能分區
# 函式有時會在前面用底線區分屬於哪個功能區
#============================
import re
from sys import exc_info, stderr
from traceback import format_exception
#============================
from .data import exception_handler, lang_from_env, normalize_lang
from .locales import msg
#============================
# 輸出行類型
mode_original = 0
mode_mesugaki = 1

class Mesugaki:
    # 語言："zh_TW"（繁體中文，預設）或 "ja"（日文）；也可用環境變數 MESUGAKI_LANG 設定
    lang = lang_from_env()
    use_original_location_hint = False
    test_mode = False

    def __init__(self, lang=None):
        if lang is not None:
            self.lang = normalize_lang(lang)
        else:
            self.lang = normalize_lang(type(self).lang)
        self.l_output = []
        self.compile_fileLine = re.compile(' *File "(.+)", line ([0-9]+), in (.+)')

    @property
    def d_table(self):
        return exception_handler.table(self.lang)

    def msg(self, key, **kwargs):
        return msg(self.lang, key, **kwargs)

    def __enter__(self):
        '''進入 with 區塊時自動呼叫'''
        print(self.msg("enter"))
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        '''離開 with 區塊時自動呼叫'''
        if exc_type is not None:
            _, exc_value, exc_traceback = exc_info()
            l_traceback = format_exception(exc_type, exc_value, exc_traceback)
            self.handle_output(exc_type, exc_value, l_traceback)
        else:
            print(self.msg("exit_ok"))
        # 回傳 True 代表吞掉例外；False 則照常拋出
        return True

    def handle_output(self, exc_type, exc_value, l_traceback):
        """共用輸出函式"""
        # 堆疊字串清單前處理：拆行並去掉空行
        l_error = []
        for string in l_traceback:
            l_error += [line for line in string.split("\n") if line != ""]
        # 第一行應該是這句；SyntaxError 等可能沒有
        if l_error and l_error[0] == "Traceback (most recent call last):":
            l_error.pop(0)
        # 去掉最後一行（例外類別與訊息），之後會改寫
        if l_error:
            l_error.pop(-1)
        self.add(self.msg("header"))
        # 進入堆疊處理迴圈
        self.loop_main(l_error)
        # 替換例外類別與訊息
        self.add(self.error(exc_type.__name__, str(exc_value)))
        self.format_output()
        if self.test_mode:
            print("\nOriginal exception was:")
            print("".join(l_traceback))

    def error(self, errorType, errorText):
        '''改寫例外訊息'''
        if errorType not in self.d_table:
            string = self.msg("unknown", type=errorType, text=errorText)
        else:
            string = self.d_table[errorType](errorText)
        if string is None:
            string = self.msg("fallback", text=errorText)
        if self.use_original_location_hint:
            # 需要顯示原文
            string += "\n" + self.msg("hint", text=errorText)
        return string

    def format_output(self):
        for content, mode in self.l_output:
            if mode == mode_original:
                print(content, file=stderr)
            elif mode == mode_mesugaki:
                print(content)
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

    def loop_main(self, l_error):
        '''堆疊處理迴圈，替換所有檔案資訊行'''
        while l_error:
            line = l_error.pop(0)
            result = self.compile_fileLine.match(line)
            if result is None:
                self.add(line)
            else:
                file, line, func = result.groups()
                if self.use_original_location_hint:
                    self.add(f'  File "{file}", line {line}, in {func}', mode_original)
                else:
                    self.add(self.msg("location", file=file, line=line, func=func), mode_mesugaki)

if __name__ == '__main__':
    with Mesugaki():
        raise Exception("Just testing")
