# 本檔案由 solomonjoeykao 於 2026-12 修改（繁體中文／日文雙語化），原作者：Stargazed-Dreamer，依 Apache License 2.0 授權。
import os
import random
from typing import Callable, Dict, Optional

s_hearts = "❤🧡💛💚💙💜"

def heart(index=None):
    '''從愛心表裡隨機或指定挑一顆愛心回傳'''
    if index is None:
        return random.choice(s_hearts)
    return s_hearts[index]

#================================================
# 語言設定

LANG_ZH_TW = "zh_TW"
LANG_JA = "ja"
SUPPORTED_LANGS = (LANG_ZH_TW, LANG_JA)
DEFAULT_LANG = LANG_ZH_TW

_LANG_ALIASES = {
    "zh_tw": LANG_ZH_TW, "zh-tw": LANG_ZH_TW, "zh_hant": LANG_ZH_TW, "zh-hant": LANG_ZH_TW,
    "zh": LANG_ZH_TW, "tw": LANG_ZH_TW, "繁中": LANG_ZH_TW, "繁體中文": LANG_ZH_TW,
    "ja": LANG_JA, "ja_jp": LANG_JA, "ja-jp": LANG_JA, "jp": LANG_JA, "日本語": LANG_JA, "日文": LANG_JA,
}

def normalize_lang(lang: Optional[str]) -> str:
    '''把各種寫法的語言代碼統一成 "zh_TW" 或 "ja"'''
    if lang is None:
        return DEFAULT_LANG
    key = str(lang).strip().lower()
    if key not in _LANG_ALIASES:
        raise ValueError(
            f"笨蛋～人家只會說 {' / '.join(SUPPORTED_LANGS)} 啦，「{lang}」是什麼東西？"
            f" / ざぁこ♡ {lang} なんて知らないもん～"
        )
    return _LANG_ALIASES[key]

def lang_from_env() -> str:
    '''從環境變數 MESUGAKI_LANG 讀取預設語言'''
    value = os.environ.get("MESUGAKI_LANG")
    try:
        return normalize_lang(value)
    except ValueError:
        return DEFAULT_LANG

#================================================
# 例外處理函式登錄表（依語言分開）

class _ExceptionHandler:
    def __init__(self):
        self.d_tables: Dict[str, Dict[str, Callable[[str], Optional[str]]]] = {
            lang: {} for lang in SUPPORTED_LANGS
        }

    def register(self, exception_name: str, handler: Callable, lang: str = DEFAULT_LANG):
        """登錄例外處理函式"""
        self.d_tables[normalize_lang(lang)][exception_name] = handler

    def table(self, lang: str) -> Dict[str, Callable[[str], Optional[str]]]:
        """取得某語言的處理函式表"""
        return self.d_tables[normalize_lang(lang)]

# 全域例外處理器實例
exception_handler = _ExceptionHandler()

def register_messages(d_messages: Dict[str, object], lang: str = DEFAULT_LANG):
    """一次登錄多個「只需要固定台詞」的例外

    值可以是字串或字串清單（清單會隨機挑一句），可用 {text}（原始訊息）與 {h}（隨機愛心）。
    """
    def make(template):
        def handler(text: str) -> str:
            chosen = random.choice(template) if isinstance(template, (list, tuple)) else template
            return chosen.format(text=text, h=heart())
        return handler
    for exception_name, template in d_messages.items():
        exception_handler.register(exception_name, make(template), lang)

def register_exception(exception_name: str, lang: str = DEFAULT_LANG):
    """例外處理登錄裝飾器

    @register_exception("ZeroDivisionError", lang="ja")
    def handle(text):
        return "ざぁこ♡"
    """
    def decorator(func: Callable):
        exception_handler.register(exception_name, func, lang)
        return func
    return decorator
