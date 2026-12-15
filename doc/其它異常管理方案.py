class _GlobalRegistry:
    """全域性登錄檔，管理所有異常處理器"""

    def __init__(self):
        self._handlers = {}
        self._default_handler = Mesugaki

    def register(self, exc_type, handler_func):
        """註冊異常處理器"""
        self._handlers[exc_type] = handler_func

    def unregister(self, exc_type):
        """登出異常處理器"""
        return self._handlers.pop(exc_type, None)

    def get_handler(self, exc_type):
        """獲取異常處理器"""
        return self._handlers.get(exc_type, self._default_handler)

    def set_default(self, handler_class):
        """設定預設處理器"""
        self._default_handler = handler_class


# 全域性登錄檔例項
_registry = _GlobalRegistry()


# ==================== 公共擴充套件介面 ====================
def register_handler(exc_type, handler_func=None):
    """裝飾器：註冊異常處理器

    用法1：作為裝飾器
    @register_handler(ValueError)
    def handle_value_error(error_text):
        return "你的值有問題啦~"

    用法2：直接註冊
    register_handler(ValueError, handle_value_error)
    """

    def decorator(func):
        _registry.register(exc_type.__name__, func)
        return func

    if handler_func is None:
        return decorator
    else:
        _registry.register(exc_type.__name__, handler_func)
        return handler_func


def unregister_handler(exc_type):
    """登出異常處理器"""
    return _registry.unregister(exc_type.__name__)