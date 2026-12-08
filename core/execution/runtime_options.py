"""公共 API 和 UI 执行选项。"""

from core.settings import settings as system_settings

API_RUNTIME_OPTIONS = (
    {"key": "BASE_URL", "label": "API 服务地址", "type": "url", "placeholder": "http://host:port"},
    {"key": "MOCK_TIMEOUT", "label": "请求超时（秒）", "type": "integer", "default": "30", "min": 1, "max": 300},
)

UI_RUNTIME_OPTIONS = (
    {"key": "BASE_URL", "label": "测试页面地址", "type": "url", "placeholder": "http://host:port"},
    {"key": "ELEMENT_SOURCE", "label": "元素数据源", "type": "select", "default": "excel", "choices": ["excel", "feishu"]},
    {"key": "BROWSER", "label": "浏览器类型", "type": "select", "default": "chromium", "choices": ["chromium", "edge", "firefox", "webkit"]},
    {"key": "BROWSER_PATH", "label": "浏览器可执行文件路径", "type": "text", "default": "", "placeholder": "留空则自动查找或使用 Playwright 浏览器"},
    {"key": "HEADLESS", "label": "无头模式", "type": "boolean", "default": "true"},
    {"key": "IMPLICIT_WAIT", "label": "操作超时（秒）", "type": "integer", "default": "10", "min": 1, "max": 300},
    {"key": "TRACE_ENABLED", "label": "记录 Playwright Trace", "type": "boolean", "default": "true"},
    {"key": "ELEMENT_HEALING_ENABLED", "label": "启用元素自愈", "type": "boolean", "default": str(system_settings.ELEMENT_HEALING_ENABLED).lower()},
    # 以下两项刻意不在控制台暴露：
    # * ELEMENT_HEALING_MODE —— mangoautomation 2.1.0 的 harness 内部把模式硬编码为 2，
    #   1/2/3 不产生任何行为差异，暴露出来只会误导使用者（恢复语义后可重新加入）。
    # * AI_API_KEY —— 真实凭据只允许通过环境变量 / CI Secret 注入，避免明文落库与页面回显。
    {"key": "AI_ELEMENT_HEALING_ENABLED", "label": "启用 AI 元素修复", "type": "boolean", "default": str(system_settings.AI_ELEMENT_HEALING_ENABLED).lower()},
    {"key": "AI_BASE_URL", "label": "AI 服务地址", "type": "url", "default": system_settings.AI_BASE_URL},
    {"key": "AI_MODEL", "label": "AI 模型", "type": "text", "default": system_settings.AI_MODEL},
    {"key": "AI_TIMEOUT", "label": "AI 请求超时（秒）", "type": "integer", "default": str(system_settings.AI_TIMEOUT), "min": 1, "max": 300},
    {"key": "AI_SEMANTIC_STRENGTH", "label": "AI 语义定位强度", "type": "integer", "default": str(system_settings.AI_SEMANTIC_STRENGTH), "min": 0, "max": 100},
)
SIMPLE_UI_RUNTIME_OPTIONS = tuple(
    option for option in UI_RUNTIME_OPTIONS if option["key"] != "TRACE_ENABLED"
)
