"""Simple demo without an LLM.

This file calls the same tool logic used by the MCP server.
It helps you test the project quickly before connecting an LLM client.
"""

from __future__ import annotations

import asyncio

from rich.console import Console
from rich.panel import Panel

from mcp_ai_assistant.config import load_settings
from mcp_ai_assistant.tool_logic import get_weather, safe_calculate

console = Console()


async def run_demo() -> None:
    settings = load_settings()

    console.print(Panel.fit("MCP AI Assistant Demo"))

    math_result = safe_calculate("25 * 4 + 10")
    console.print(f"Calculator tool result: {math_result}")

    weather_result = await get_weather(settings.default_city)
    console.print(f"Weather tool result: {weather_result}")

    console.print("\nStart the MCP server with:")
    console.print("[bold]python -m mcp_ai_assistant.server[/bold]")


def main() -> None:
    asyncio.run(run_demo())


if __name__ == "__main__":
    main()
