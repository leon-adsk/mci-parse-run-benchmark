import json
from src.types import ExtractedCode
from src.injection import inject_mock_mci
from src.execution import run_in_container

def test_mock_injection_integration():
    """
    Test that the injected MockMCI class works correctly when run in a container.
    """
    user_code = """
response = mci.dispatch("search_tool", query="python docker sdk")
print(f"Received: {response}")
"""
    
    extracted = ExtractedCode(
        code=user_code,
        language="python",
        metadata={},
        raw_block=""
    )
    
    full_script = inject_mock_mci(extracted)
    result = run_in_container(full_script)
    
    assert result.exit_code == 0
    
    output_lines = result.stdout.strip().split('\n')
    
    log_line = next((line for line in output_lines if 'mci_call' in line), None)
    assert log_line is not None, "Did not find mci call log in stdout"
    
    log_data = json.loads(log_line)
    assert log_data["type"] == "mci_call"
    assert log_data["tool"] == "search_tool"
    assert log_data["arguments"]["query"] == "python docker sdk"
    
    assert "Received: mock_response_data" in result.stdout

def test_injection_rejects_non_python():
    """Test that injecting non-python code raises a ValueError."""
    import pytest
    
    extracted = ExtractedCode(
        code="console.log('hello')",
        language="javascript",
        metadata={},
        raw_block=""
    )
    
    with pytest.raises(ValueError, match="Unsupported language"):
        inject_mock_mci(extracted)
