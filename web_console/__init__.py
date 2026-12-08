"""Mango Pytest 本地 Web 控制台。"""

__all__ = ["create_app"]


def __getattr__(name: str):
    # Collection runs in the selected project's Python, which only needs the pytest plugin.
    if name == "create_app":
        from web_console.app import create_app

        return create_app
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
