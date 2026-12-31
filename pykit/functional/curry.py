"""Once decorator and partial helper."""

from __future__ import annotations

from functools import wraps
from typing import Any, Callable, TypeVar

F = TypeVar("F", bound=Callable[..., Any])


def once(func: F) -> F:
    """Invoke func at most once and cache its return value."""
    called = False
    value: Any = None

    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        nonlocal called, value
        if not called:
            value = func(*args, **kwargs)
            called = True
        return value

    return wrapper  # type: ignore[return-value]
