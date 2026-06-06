from typing import Literal

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Fast")


@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two number together"""
    return a + b


if __name__ == "__main__":
    transport: Literal["sse", "stdio"] = "stdio"
    print(f"Running server with {transport} transport")
    mcp.run(transport)
