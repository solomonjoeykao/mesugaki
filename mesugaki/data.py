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
# 角色（persona）與毒舌模式
#   mesugaki：雌小鬼（預設）
#   onee    ：成年的大姊姊，口吻成熟、會撩人
# 毒舌模式（savage）是角色的變體，台詞表名稱為 "<角色>_savage"；找不到時退回一般版

PERSONA_MESUGAKI = "mesugaki"
PERSONA_ONEE = "onee"
SUPPORTED_PERSONAS = (PERSONA_MESUGAKI, PERSONA_ONEE)
DEFAULT_PERSONA = PERSONA_MESUGAKI
SAVAGE_SUFFIX = "_savage"

_PERSONA_ALIASES = {
    "mesugaki": PERSONA_MESUGAKI, "msgk": PERSONA_MESUGAKI, "雌小鬼": PERSONA_MESUGAKI, "メスガキ": PERSONA_MESUGAKI,
    "onee": PERSONA_ONEE, "oneesan": PERSONA_ONEE, "onee-san": PERSONA_ONEE, "onee_san": PERSONA_ONEE,
    "大姊姊": PERSONA_ONEE, "大姐姐": PERSONA_ONEE, "お姉さん": PERSONA_ONEE, "おねえさん": PERSONA_ONEE,
}

def normalize_persona(persona: Optional[str]) -> str:
    if persona is None:
        return DEFAULT_PERSONA
    key = str(persona).strip().lower()
    if key not in _PERSONA_ALIASES:
        raise ValueError(f"角色只有 {' / '.join(SUPPORTED_PERSONAS)} 喔，「{persona}」是誰？")
    return _PERSONA_ALIASES[key]

def persona_from_env() -> str:
    try:
        return normalize_persona(os.environ.get("MESUGAKI_PERSONA"))
    except ValueError:
        return DEFAULT_PERSONA

def savage_from_env() -> bool:
    return os.environ.get("MESUGAKI_SAVAGE", "").strip().lower() in ("1", "true", "yes", "on")

def table_chain(persona: str, savage: bool):
    """依優先順序回傳要查的台詞表名稱"""
    persona = normalize_persona(persona)
    return [persona + SAVAGE_SUFFIX, persona] if savage else [persona]

#================================================
# 例外處理函式登錄表（依「台詞表 × 語言」分開）

_Table = Dict[str, Callable[[str], Optional[str]]]

class _ExceptionHandler:
    def __init__(self):
        self.d_tables: Dict[tuple, _Table] = {}

    def register(self, exception_name: str, handler: Callable, lang: str = DEFAULT_LANG,
                 persona: str = DEFAULT_PERSONA):
        """登錄例外處理函式；persona 也可以是 "mesugaki_savage" 這種變體名稱"""
        self.d_tables.setdefault((persona, normalize_lang(lang)), {})[exception_name] = handler

    def table(self, lang: str, persona: str = DEFAULT_PERSONA) -> _Table:
        """取得某個台詞表（不存在時回傳空 dict）"""
        return self.d_tables.get((persona, normalize_lang(lang)), {})

    def tables(self, lang: str, persona: str = DEFAULT_PERSONA, savage: bool = False):
        """依優先順序回傳要查的台詞表"""
        return [self.table(lang, name) for name in table_chain(persona, savage)]

# 全域例外處理器實例
exception_handler = _ExceptionHandler()

def register_messages(d_messages: Dict[str, object], lang: str = DEFAULT_LANG, persona: str = DEFAULT_PERSONA):
    """一次登錄多個「只需要固定台詞」的例外

    值可以是字串或字串清單（清單會隨機挑一句），可用 {text}（原始訊息）與 {h}（隨機愛心）。
    """
    def make(template):
        def handler(text: str) -> str:
            chosen = random.choice(template) if isinstance(template, (list, tuple)) else template
            return chosen.format(text=text, h=heart())
        return handler
    for exception_name, template in d_messages.items():
        exception_handler.register(exception_name, make(template), lang, persona)

def register_exception(exception_name: str, lang: str = DEFAULT_LANG, persona: str = DEFAULT_PERSONA):
    """例外處理登錄裝飾器

    @register_exception("ZeroDivisionError", lang="ja")
    def handle(text):
        return "ざぁこ♡"
    """
    def decorator(func: Callable):
        exception_handler.register(exception_name, func, lang, persona)
        return func
    return decorator
