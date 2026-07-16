"""MCP server that exposes external tools to an AI assistant."""

from __future__ import annotations

from mcp.server.fastmcp import FastMCP

from mcp_ai_assistant.tool_logic import (
    fetch_url_text,
    get_weather,
    read_local_text_file,
    safe_calculate,
)

mcp = FastMCP("mcp-ai-assistant-tools")


@mcp.tool()
def calculate(expression: str) -> str:
    """Calculate a simple math expression, such as '12 * (4 + 5)'."""
    try:
        result = safe_calculate(expression)
        return str(result)
    except Exception as exc:  # noqa: BLE001
        return f"Calculation error: {exc}"


@mcp.tool()
async def weather(city: str) -> str:
    """Get the current weather for a city using a public external service."""
    try:
        return await get_weather(city)
    except Exception as exc:  # noqa: BLE001
        return f"Weather error: {exc}"


@mcp.tool()
def read_file(path: str, max_chars: int = 4000) -> str:
    """Read a local text file and return a short preview."""
    try:
        return read_local_text_file(path, max_chars=max_chars)
    except Exception as exc:  # noqa: BLE001
        return f"File read error: {exc}"


@mcp.tool()
async def fetch_url(url: str, max_chars: int = 3000) -> str:
    """Fetch a web page and return a short text preview."""
    try:
        return await fetch_url_text(url, max_chars=max_chars)
    except Exception as exc:  # noqa: BLE001
        return f"URL fetch error: {exc}"


def main() -> None:
    """Run the MCP server over stdio."""
    mcp.run()


if __name__ == "__main__":
    main()
