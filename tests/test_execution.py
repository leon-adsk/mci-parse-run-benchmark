import pytest
from src.execution import run_in_container

def test_run_success():
    """Test running a simple python script in a real container."""
    code = "print('Hello World')"
    result = run_in_container(code)
    
    assert result.exit_code == 0
    assert "Hello World" in result.stdout
    assert result.stderr == ""

def test_run_timeout():
    """Test that a long-running script is killed."""

    # sleep for 2 seconds while timeout is 1 second
    code = "import time; time.sleep(2); print('Finished')"
    result = run_in_container(code, timeout=1)
    
    assert result.exit_code == 124
    assert "timed out" in result.stderr
    assert "Finished" not in result.stdout

def test_network_isolation():
    """Test that the container cannot access the network."""
    code = """
import socket
try:
    socket.create_connection(("8.8.8.8", 53), timeout=1)
    print("Connected")
except OSError:
    print("Network Unreachable")
"""
    result = run_in_container(code)
    
    assert result.exit_code == 0
    assert "Network Unreachable" in result.stdout
