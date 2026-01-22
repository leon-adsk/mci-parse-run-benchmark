from src.extraction import extract_code_blocks

def test_extract_multiple_blocks():
    markdown_content = """
        # MCI Test Case

        This is the first block:
        ```ts filename=hello.js timeout=5 env=node
        console.log("Hello world")
        ```

        And a second block:
        ```python timeout=10
        print("Second block")
        ```"""

    blocks = extract_code_blocks(markdown_content)
    
    assert len(blocks) == 2
    
    # first block
    assert blocks[0].metadata["filename"] == "hello.js"
    assert blocks[0].metadata["timeout"] == "5"
    assert blocks[0].metadata["env"] == "node"
    assert "console.log(\"Hello world\")" in blocks[0].code
    
    #  second block
    assert blocks[1].metadata["timeout"] == "10"
    assert "print(\"Second block\")" in blocks[1].code
