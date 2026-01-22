from src.types import ExtractedCode

MOCK_MCI_CODE = """
import sys
import json

class MockMCI:
    def dispatch(self, tool_name, **kwargs):
        log_entry = {
            "type": "mci_call",
            "tool": tool_name,
            "arguments": kwargs
        }
        print(json.dumps(log_entry), flush=True)
        
        return "mock_response_data"

mci = MockMCI()

### User Code Starts Here ###
"""

def inject_mock_mci(extracted: ExtractedCode) -> str:
    """
    Prepends the MockMCI class to the extracted code.
    Returns the full executable python script as a string.

    Raises ValueError: If the extracted code block is not identified as Python.
    """
    if extracted.language not in {'python', 'py', 'python3'}:
        raise ValueError(f"Unsupported language: '{extracted.language}'. Only Python is supported.")

    return MOCK_MCI_CODE + extracted.code
