"""YtMCP - YouTube Model Context Protocol Server.

A production-grade MCP server providing read-only access to YouTube data
through 16 specialized tools across search, video intelligence, and channel forensics.
"""

__version__ = "0.1.0"
__all__ = ["main"]

from .server import main
