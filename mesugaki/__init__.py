# 本檔案由 solomonjoeykao 於 2026-12 修改（繁體中文／日文雙語化），原作者：Stargazed-Dreamer，依 Apache License 2.0 授權。
import sys
from traceback import format_exception
from .main import Mesugaki
from .data import normalize_lang, register_exception, SUPPORTED_LANGS

__all__ = ["Mesugaki", "alwaysMesugaki", "stopMesugaki", "set_language", "register_exception"]

def set_language(lang):
    """切換全域語言："zh_TW"（繁體中文）或 "ja"（日文）"""
    Mesugaki.lang = normalize_lang(lang)

# ========================================
# 自動載入 handlers 目錄下的台詞（custom_errors 最後載入，方便覆寫）
import importlib
from pathlib import Path

def _load_handlers():
    """自動載入 handlers 目錄下的所有模組"""
    handlers_dir = Path(__file__).parent / "handlers"
    if not handlers_dir.exists():
        return
    
    module_files = sorted(handlers_dir.glob("*.py"), key=lambda p: (p.stem.startswith("custom"), p.stem))
    for module_file in module_files:
        if module_file.name.startswith("_"):
            continue
        module_name = f"mesugaki.handlers.{module_file.stem}"
        importlib.import_module(module_name)
# 在套件初始化時載入
_load_handlers()

# ========================================
# 延遲初始化控制：讓 import alwaysMesugaki 就能直接啟用
_installed = False
_original_excepthook = None

def _install_global_hook():
    global _installed, _original_excepthook
    if not _installed:
        _original_excepthook = sys.excepthook

        def _global_hook(exc_type, exc_value, exc_tb):
            l_traceback = format_exception(exc_type, exc_value, exc_tb)
            m = Mesugaki()
            m.handle_output(exc_type, exc_value, l_traceback)

        sys.excepthook = _global_hook
        _installed = True

def _uninstall_global_hook():
    global _installed, _original_excepthook
    if _installed and _original_excepthook is not None:
        sys.excepthook = _original_excepthook
        _installed = False

class _AlwaysMesugaki:
    def __init__(self):
        _install_global_hook()

    def __del__(self):
        _uninstall_global_hook()

    def stop(self):
        self.__del__()

def _get_always_mesugaki():
    if not hasattr(__name__, "alwaysMesugaki"):
        global alwaysMesugaki
        alwaysMesugaki = _AlwaysMesugaki()
    return alwaysMesugaki

def __getattr__(name):
    if name == "alwaysMesugaki":
        return _get_always_mesugaki()
    elif name == "stopMesugaki":
        _uninstall_global_hook()
        return None
    raise AttributeError(f"module {__name__} has no attribute {name}")
