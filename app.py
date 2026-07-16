"""Convenience entry point for local testing.

Run the MCP server:
    python app.py

Run the demo:
    python app.py --demo
"""

from __future__ import annotations

import sys

from mcp_ai_assistant.demo import main as demo_main
from mcp_ai_assistant.server import main as server_main


if __name__ == "__main__":
    if "--demo" in sys.argv:
        demo_main()
    else:
        server_main()
