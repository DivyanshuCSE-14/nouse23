"""Function composition helpers."""

from __future__ import annotations

from typing import Any, Callable


def compose(*funcs: Callable[[Any], Any]) -> Callable[[Any], Any]:
    """Return f(g(x)) for compose(f, g)."""

    def composed(value: Any) -> Any:
        result = value
        for fn in reversed(funcs):
            result = fn(result)
        return result

    return composed


def pipe(value: Any, *funcs: Callable[[Any], Any]) -> Any:
    """Thread value left-to-right through funcs."""
    result = value
    for fn in funcs:
        result = fn(result)
    return result
