from fastmcp import FastMCP

mcp = FastMCP(
    name="letter_counter",
    version="0.1.0",
    description="Count the number of times a letter appears in a word.",
)

@mcp.tool()
def letter_counter(word: str, letter: str) -> int:
    """Count the number of times a letter appears in a word.
    
    Args:
        word: The word to count the letter in.
        letter: The letter to count in the word.

    Returns:
        The number of times the letter appears in the word.
    """
    return word.lower().count(letter.lower()) 


if __name__ == "__main__":
    mcp.run(transport="stdio")
