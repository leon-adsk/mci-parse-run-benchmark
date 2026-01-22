from src.types import ExtractedCode

def inject_mock_mci(extracted: ExtractedCode) -> str:
    """
    Prepends the MockMCI class to the extracted code.
    
    Mechanism:
    - Prepend-style injection.
    - Defines `MockMCI` class which intercepts `mci.dispatch`.
    
    Returns:
        The full executable python script as a string.
    """
    pass
