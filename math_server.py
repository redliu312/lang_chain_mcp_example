#!/usr/bin/env python3
"""
Simple Math MCP Server
Based on the LangChain MCP Adapters quickstart example
"""

from langchain_core.tools import tool
from langchain_mcp_adapters.tools import to_fastmcp
from mcp.server.fastmcp import FastMCP


@tool
def add(a: int, b: int) -> int:
    """Add two numbers together"""
    return a + b


@tool
def subtract(a: int, b: int) -> int:
    """Subtract b from a"""
    return a - b


@tool
def multiply(a: int, b: int) -> int:
    """Multiply two numbers"""
    return a * b


@tool
def divide(a: float, b: float) -> float:
    """Divide a by b"""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


@tool
def power(base: float, exponent: float) -> float:
    """Raise base to the power of exponent"""
    return base ** exponent


def main():
    # Convert LangChain tools to FastMCP tools
    fastmcp_tools = [
        to_fastmcp(add),
        to_fastmcp(subtract),
        to_fastmcp(multiply),
        to_fastmcp(divide),
        to_fastmcp(power)
    ]
    
    # Create FastMCP server
    mcp = FastMCP("Math", tools=fastmcp_tools)
    
    # Run the server
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()