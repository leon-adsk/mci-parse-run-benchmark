from src.types import ExecutionResult

def run_in_container(script_content: str, timeout: int = 30) -> ExecutionResult:
    """
    Executes the provided script content in an ephemeral Docker container.
    
    Runtime: python:3.9-slim
    Constraints:
    - Network: Disabled
    - Filesystem: Read-only/Volatile
    - Memory: 128MB
    
    Returns:
        ExecutionResult containing stdout/stderr and exit code.
    """
    ...
