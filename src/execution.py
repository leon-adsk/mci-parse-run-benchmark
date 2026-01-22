import docker
import time
from src.types import ExecutionResult

def run_in_container(script_content: str, timeout: int = 30) -> ExecutionResult:
    """
    Executes the provided script content in an ephemeral Docker container using the docker SDK.
    
    Runtime: python:3.9-slim
    Network: Disabled
    Filesystem: Read-only/Volatile (via container ephemeral nature)
    Memory: 128MB
    """
    client = docker.from_env()
    container = None
    
    try:
        container = client.containers.run(
            image="python:3.9-slim",
            command=["python", "-c", script_content],
            detach=True,
            mem_limit="128m",
            network_disabled=True
        )

        start_time = time.time()
        while (time.time() - start_time) < timeout:
            container.reload()
            if container.status == 'exited':
                break
            time.sleep(0.1)
        else:
            # timeout
            try:
                container.kill()
            except Exception:
                pass # TODO: handle this
                
            return ExecutionResult(
                stdout="",
                stderr=f"Execution timed out after {timeout} seconds.",
                exit_code=124
            )

        result = container.wait()
        exit_code = result.get('StatusCode', 0)
        
        stdout = container.logs(stdout=True, stderr=False).decode('utf-8', errors='replace')
        stderr = container.logs(stdout=False, stderr=True).decode('utf-8', errors='replace')
        
        return ExecutionResult(
            stdout=stdout,
            stderr=stderr,
            exit_code=exit_code
        )

    except Exception as e:
        return ExecutionResult(
            stdout="", 
            stderr=f"System Error: {str(e)}", 
            exit_code=1
        )
    finally:
        if container:
            try:
                container.remove(force=True)
            except Exception:
                pass
