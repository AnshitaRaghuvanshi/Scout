from abc import ABC, abstractmethod
from scout.core.models import Tool, ToolResult

class MCPServer(ABC):
    """Abstract base class eac mcp server must implement"""

    @property
    @abstractmethod
    def server_type(self) -> str:
        """Return server type identifier"""
        ...
    
    @abstractmethod
    def get_tools(self) -> list[Tool]:
        """Returns list of tools this server exposes"""
        ...
    
    @abstractmethod
    def execute(self, tool_name: str, params: dict) -> ToolResult:
        """Execute a tool and return result"""
        ...
    
    def __repr__(self):
        return f"{self.__class__.__name__}(type={self.server_type})"

