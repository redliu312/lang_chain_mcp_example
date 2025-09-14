#!/usr/bin/env python3
"""
LangChain MCP Adapters Quickstart Example
This demonstrates how to use MCP tools in LangChain with LangGraph
"""

import asyncio
import os
from contextlib import asynccontextmanager
from pathlib import Path

from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import create_react_agent
from langchain_openai import ChatOpenAI


async def make_graph():
    """Create a LangGraph agent with MCP tools"""
    
    # Get the absolute path to the math server
    current_dir = Path(__file__).parent.absolute()
    math_server_path = str(current_dir / "math_server.py")
    
    # Configure MCP client with math server
    client = MultiServerMCPClient({
        "math": {
            "command": "python",
            "args": [math_server_path],
            "transport": "stdio",
        }
    })
    
    # Get tools from MCP servers
    tools = await client.get_tools()
    print(f"Available tools: {[tool.name for tool in tools]}")
    
    # Create LangGraph agent with OpenAI-compatible model and MCP tools
    # Get configuration from environment variables
    api_key = os.getenv("OPENAI_API_KEY")
    base_url = os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1")
    model_name = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
    
    print(f"🔧 Model Configuration:")
    print(f"   Base URL: {base_url}")
    print(f"   Model: {model_name}")
    print(f"   API Key: {'✅ Set' if api_key else '❌ Not set'}")
    print()
    
    model = ChatOpenAI(
        model=model_name,
        temperature=0,
        base_url=base_url,
        api_key=api_key
    )
    agent = create_react_agent(model, tools)
    
    return agent, client


async def run_example():
    """Run the quickstart example"""
    print("🚀 Starting LangChain MCP Adapters Quickstart Example")
    print("=" * 60)
    
    # Check for API configuration
    if not os.getenv("OPENAI_API_KEY"):
        print("⚠️  Warning: OPENAI_API_KEY not found in environment variables")
        print("Please set your API key and optionally OPENAI_BASE_URL and OPENAI_MODEL")
        print("You can still see the available tools below:")
        print()
        
        # Show example configurations
        print("📝 Example configurations:")
        print("   For OpenAI: OPENAI_API_KEY=sk-... OPENAI_BASE_URL=https://api.openai.com/v1")
        print("   For Ollama: OPENAI_API_KEY=ollama OPENAI_BASE_URL=http://localhost:11434/v1")
        print("   For LM Studio: OPENAI_API_KEY=lm-studio OPENAI_BASE_URL=http://localhost:1234/v1")
        print()
    
    try:
        # Create agent and client
        agent, client = await make_graph()
        
        # Example questions to test the math tools
        test_questions = [
            "What is 15 + 27?",
            "Calculate 8 * 9 and then subtract 5",
            "What is 2 to the power of 8?",
            "Divide 144 by 12"
        ]
        
        if os.getenv("OPENAI_API_KEY"):
            print("🤖 Testing the agent with math questions:")
            print()
            
            for question in test_questions:
                print(f"❓ Question: {question}")
                try:
                    # Stream the agent's response
                    async for chunk in agent.astream(
                        {"messages": [("human", question)]},
                        {"configurable": {"thread_id": "test"}}
                    ):
                        if "agent" in chunk:
                            for message in chunk["agent"]["messages"]:
                                if hasattr(message, 'content') and message.content:
                                    print(f"🤖 Answer: {message.content}")
                                    break
                    print("-" * 40)
                except Exception as e:
                    print(f"❌ Error: {str(e)}")
                    print("-" * 40)
        
        # Clean up
        await client.close()
        
    except Exception as e:
        print(f"❌ Error setting up the example: {str(e)}")
        print("Make sure all dependencies are installed:")
        print("pip install -r requirements.txt")


async def main():
    """Main entry point"""
    await run_example()


if __name__ == "__main__":
    # Load environment variables if .env file exists
    try:
        from dotenv import load_dotenv
        load_dotenv()
    except ImportError:
        pass
    
    # Run the example
    asyncio.run(main())