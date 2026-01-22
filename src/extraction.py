import re
from typing import List
from src.types import ExtractedCode

def extract_code_blocks(markdown_content: str) -> List[ExtractedCode]:
    """
    Parses the input markdown and extracts code blocks and metadata.
    Returns a list of ExtractedCode objects with code and metadata.
    """
    # Regex:
    # 1. ^\s*``` : Start of block (allowing indentation)
    # 2. (?P<infostring>.*) : Capture everything else on the first line (language + metadata)
    # 3. \n : Newline after fence
    # 4. (?P<code>[\s\S]*?) : Non-greedy capture of code content
    # 5. \n\s*``` : End of block
    pattern = re.compile(r"^\s*```(?P<infostring>.*)\n(?P<code>[\s\S]*?)\n\s*```", re.MULTILINE)
    
    blocks = []
    
    for match in pattern.finditer(markdown_content):
        infostring = match.group("infostring").strip()
        code = match.group("code")
        
        metadata = {}
        
        # format: [language] [key=value] [key=value] ...
        parts = infostring.split()
        language = "text" # default
        
        for part in parts:
            if "=" in part:
                key, value = part.split("=", 1)
                metadata[key] = value
            else:
                # if it's not key=value it's the language
                language = part.lower()

        blocks.append(ExtractedCode(
            code=code,
            language=language,
            metadata=metadata,
            raw_block=match.group(0)
        ))
        
    return blocks
