"""Pure Python logic used by the MCP tools.

Keeping the logic separate makes the project easier to test.
"""

from __future__ import annotations

import ast
import operator
from pathlib import Path
from typing import Any

import httpx


_ALLOWED_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
}


def safe_calculate(expression: str) -> float:
    """Safely evaluate a simple math expression.

    This avoids using eval(), so only numbers and math operators are allowed.
    """
    node = ast.parse(expression, mode="eval")
    return float(_eval_node(node.body))


def _eval_node(node: ast.AST) -> Any:
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return node.value
    if isinstance(node, ast.BinOp) and type(node.op) in _ALLOWED_OPERATORS:
        left = _eval_node(node.left)
        right = _eval_node(node.right)
        return _ALLOWED_OPERATORS[type(node.op)](left, right)
    if isinstance(node, ast.UnaryOp) and type(node.op) in _ALLOWED_OPERATORS:
        value = _eval_node(node.operand)
        return _ALLOWED_OPERATORS[type(node.op)](value)
    raise ValueError("Only simple math expressions are allowed.")


def read_local_text_file(path: str, max_chars: int = 4000) -> str:
    """Read a local text file and return a limited amount of text."""
    file_path = Path(path).expanduser().resolve()
    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")
    if not file_path.is_file():
        raise ValueError(f"Path is not a file: {file_path}")
    return file_path.read_text(encoding="utf-8", errors="replace")[:max_chars]


async def get_weather(city: str) -> str:
    """Get a simple weather summary from wttr.in.

    This uses a public endpoint and does not need an API key.
    """
    url = f"https://wttr.in/{city}?format=3"
    async with httpx.AsyncClient(timeout=10) as client:
        response = await client.get(url)
        response.raise_for_status()
        return response.text.strip()


async def fetch_url_text(url: str, max_chars: int = 3000) -> str:
    """Fetch a URL and return a small text preview."""
    async with httpx.AsyncClient(timeout=10, follow_redirects=True) as client:
        response = await client.get(url)
        response.raise_for_status()
        text = response.text.replace("\r", " ").replace("\n", " ")
        return " ".join(text.split())[:max_chars]
