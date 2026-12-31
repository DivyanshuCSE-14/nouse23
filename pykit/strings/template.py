"""Minimal {{key}} template renderer."""

from __future__ import annotations

import re
from typing import Mapping


def render_template(template: str, context: Mapping[str, object]) -> str:
    def replace(match: re.Match[str]) -> str:
        key = match.group(1).strip()
        return str(context[key]) if key in context else match.group(0)

    return re.sub(r"\{\{\s*([a-zA-Z0-9_.-]+)\s*\}\}", replace, template)
