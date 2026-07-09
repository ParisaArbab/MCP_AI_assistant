from pathlib import Path

import pytest

from mcp_ai_assistant.tool_logic import read_local_text_file, safe_calculate


def test_safe_calculate_addition():
    assert safe_calculate("2 + 3") == 5.0


def test_safe_calculate_order_of_operations():
    assert safe_calculate("2 + 3 * 4") == 14.0


def test_safe_calculate_rejects_unsafe_code():
    with pytest.raises(ValueError):
        safe_calculate("__import__('os').system('echo unsafe')")


def test_read_local_text_file(tmp_path: Path):
    file_path = tmp_path / "note.txt"
    file_path.write_text("hello world", encoding="utf-8")
    assert read_local_text_file(str(file_path)) == "hello world"
