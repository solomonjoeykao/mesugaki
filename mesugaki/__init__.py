# 本檔案由 solomonjoeykao 於 2026-12 修改（繁體中文／日文雙語化），原作者：Stargazed-Dreamer，依 Apache License 2.0 授權。
import sys
from traceback import format_exception
from .main import Mesugaki
from .data import normalize_lang, normalize_persona, register_exception, SUPPORTED_LANGS, SUPPORTED_PERSONAS

__all__ = ["Mesugaki", "alwaysMesugaki", "stopMesugaki", "set_language", "set_persona", "set_savage", "register_exception"]

def set_language(lang):
    """切換全域語言："zh_TW"（繁體中文）或 "ja"（日文）"""
    Mesugaki.lang = normalize_lang(lang)

def set_persona(persona):
    """切換全域角色："mesugaki"（雌小鬼）或 "onee"（成年大姊姊）"""
    Mesugaki.persona = normalize_persona(persona)

def set_savage(enabled=True):
    """開關毒舌模式"""
    Mesugaki.savage = bool(enabled)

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
_original_threading_hook = None

def _install_global_hook():
    global _installed, _original_excepthook, _original_threading_hook
    if _installed:
        return
    import threading
    from .main import is_shown
    _original_excepthook = sys.excepthook
    _original_threading_hook = threading.excepthook

    def _global_hook(exc_type, exc_value, exc_tb):
        if is_shown(exc_value):
            return
        Mesugaki().handle_output(exc_type, exc_value, format_exception(exc_type, exc_value, exc_tb))

    def _thread_hook(args):
        if args.exc_type is SystemExit or is_shown(args.exc_value):
            return
        m = Mesugaki()
        name = args.thread.name if args.thread is not None else "?"
        m.add(m.msg("thread", name=name))
        m.handle_output(args.exc_type, args.exc_value)

    sys.excepthook = _global_hook
    threading.excepthook = _thread_hook
    _installed = True

def _uninstall_global_hook():
    global _installed
    if not _installed:
        return
    import threading
    sys.excepthook = _original_excepthook
    threading.excepthook = _original_threading_hook
    _installed = False

class _AlwaysMesugaki:
    def __init__(self):
        _install_global_hook()

    def stop(self):
        _uninstall_global_hook()

def __getattr__(name):
    if name == "alwaysMesugaki":
        # 每次 import 都會（重新）啟用，所以 stop() 之後再 import 也有效
        return _AlwaysMesugaki()
    elif name == "stopMesugaki":
        _uninstall_global_hook()
        return None
    raise AttributeError(f"module {__name__} has no attribute {name}")
