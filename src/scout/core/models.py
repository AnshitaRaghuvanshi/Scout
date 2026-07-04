from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Any

class ServerType(Enum):
    REDDIT = "reddit"
    WEATHER = "weather"
    MAPS = "maps"
    NEWS = "news"
    MEMORY = "memory"

@dataclass
class ToolParameter:
    name: str
    type: str
    description: str
    required: bool = True

@dataclass
class Tool:
    name: str
    description: str
    parameters: list[ToolParameter] = field(default_factory=list)
    server_type: ServerType = ServerType.REDDIT

@dataclass
class ToolResult:
    tool_name: str
    success: bool
    data: Any
    error: str | None = None
    timestamp: datetime = field(default_factory=datetime.now)

@dataclass
class ResearchQuery:
    question: str
    destination: str | None = None
    created_at: datetime = field(default_factory=datetime.now)

@dataclass
class ResearchResult:
    query: ResearchQuery
    answer: str
    sources: list[ToolResult] = field(default_factory=list)
    confidence: float = 0.0



