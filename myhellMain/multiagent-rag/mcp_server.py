from pathlib import Path
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("DocumentServer")


@mcp.tool()
def list_documents() -> list[str]:
    """
    Lists every PDF inside the docs folder.
    """
    docs = Path("docs")

    if not docs.exists():
        return []

    return [file.name for file in docs.glob("*.pdf")]


@mcp.tool()
def document_exists(filename: str) -> bool:
    """
    Checks whether a PDF exists.
    """
    return (Path("docs") / filename).exists()


@mcp.tool()
def count_documents() -> int:
    """
    Counts PDFs inside docs.
    """
    docs = Path("docs")

    if not docs.exists():
        return 0

    return len(list(docs.glob("*.pdf")))


if __name__ == "__main__":
    mcp.run()