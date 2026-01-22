from dataclasses import dataclass
from typing import Dict, Optional

@dataclass
class ExtractedCode:
    """
    Represents the code and metadata extracted from a markdown block.
    """
    code: str
    language: str
    metadata: Dict[str, str]
    raw_block: str

@dataclass
class ExecutionResult:
    """
    The result of running the injected code in the container.
    """
    stdout: str
    stderr: str
    exit_code: int
