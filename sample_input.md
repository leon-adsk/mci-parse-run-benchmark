# Benchmark Test

Here is a correct solution:
```python timeout=10
print("Starting search...")
mci.dispatch("search_tool", query="benchmark results")
print("Search complete.")
```

Here is a bash script (should be skipped):
```bash
echo "Hello"
```

Here is a buggy python script:
```python
print("About to crash")
raise ValueError("Oops")
```
