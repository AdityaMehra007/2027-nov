"""
OMEGA-MCP: Model Context Protocol (MCP) Fleet Hub
Architect: Aditya Mehra (https://github.com/AdityaMehra007)
"""

__version__ = "1.0.0"
__author__ = "Aditya Mehra"
__email__ = "ashishiash007@gmail.com"

from .server import OmegaMCPServer
from .tools import get_registered_tools, register_tool

__all__ = ["OmegaMCPServer", "__version__", "get_registered_tools", "register_tool"]
