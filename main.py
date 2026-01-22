import argparse
import sys
import json
from pathlib import Path
from typing import List, Dict, Any
from src.extraction import extract_code_blocks
from src.injection import inject_mock_mci
from src.execution import run_in_container

def parse_mci_calls(stdout: str) -> List[Dict[str, Any]]:
    """
    Extracts the structured MCI tool calls from the container's stdout.
    The mock prints lines like: {"type": "mci_call", ...}
    """
    calls = []
    for line in stdout.splitlines():
        try:
            data = json.loads(line)
            if isinstance(data, dict) and data.get("type") == "mci_call":
                calls.append({
                    "tool": data.get("tool"),
                    "arguments": data.get("arguments")
                })
        except json.JSONDecodeError:
            continue
    return calls

def main():
    parser = argparse.ArgumentParser(description="MCI Benchmark Prototype (JSON Output)")
    parser.add_argument("file", help="Path to the markdown file containing code blocks")
    args = parser.parse_args()

    file_path = Path(args.file)
    if not file_path.exists():
        print(json.dumps({"error": f"File '{file_path}' not found."}))
        sys.exit(1)

    content = file_path.read_text(encoding="utf-8")
    extracted_blocks = extract_code_blocks(content)
    
    results = []

    for i, block in enumerate(extracted_blocks):
        block_result = {
            "index": i,
            "language": block.language,
            "metadata": block.metadata,
            "status": "pending",
            "execution": None,
            "tool_calls": []
        }

        if block.language not in ('python', 'py', 'python3'):
            block_result["status"] = "skipped_unsupported_language"
            results.append(block_result)
            continue

        try:
            # inject
            script = inject_mock_mci(block)
            
            # execute
            timeout = int(block.metadata.get("timeout", 30))
            exec_res = run_in_container(script, timeout=timeout)
            
            # parse tool calls from stdout
            tool_calls = parse_mci_calls(exec_res.stdout)
            
            block_result["status"] = "success" if exec_res.exit_code == 0 else "failed"
            block_result["execution"] = {
                "exit_code": exec_res.exit_code,
                "stdout": exec_res.stdout,
                "stderr": exec_res.stderr
            }
            block_result["tool_calls"] = tool_calls

        except Exception as e:
            block_result["status"] = "system_error"
            block_result["error"] = str(e)
        
        results.append(block_result)

    output = {
        "file": str(file_path),
        "total_blocks": len(extracted_blocks),
        "results": results
    }
    
    print(json.dumps(output, indent=2))

if __name__ == "__main__":
    main()
