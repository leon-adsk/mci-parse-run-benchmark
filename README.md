# MCI Benchmark Prototype

## System Overview
A lightweight infrastructure for benchmarking LLM tool usage. The system extracts code from unstructured Markdown, injects a mock interface, and executes the result in an isolated container.

## Architecture

### 1. Extraction Layer
* **Logic:** Regex-based parsing of triple-backtick delimiters.
* **Metadata:** Extracts key-value pairs (e.g., `timeout`, `env`) from the first line of the code block.
* **Output:** Separated metadata dictionary and code body.

### 2. Injection Layer
* **Mechanism:** Prepend-style injection.
* **Component:** `MockMCI` class simulates the production `mci` library.
* **Behavior:** Intercepts `mci.dispatch` calls, logs arguments to stdout, and returns deterministic dummy data for assertion testing.

### 3. Execution Layer
* **Runtime:** Ephemeral Docker containers (`python:3.9-slim`).
* **Isolation:**
    * **Network:** Disabled.
    * **Filesystem:** Volatile; destroyed on exit.
    * **Resources:** Hard memory limits (128MB).
* **Telemetry:** Captures stdout/stderr and exit codes for analysis.
