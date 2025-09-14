# LangChain MCP Adapters Quickstart Example

This project demonstrates how to use the [LangChain MCP Adapters](https://github.com/langchain-ai/langchain-mcp-adapters) to integrate Model Context Protocol (MCP) servers with LangChain and LangGraph.

## What This Example Shows

- **Creating an MCP Server**: A simple math server using LangChain tools converted to FastMCP
- **Using MCP Tools in LangChain**: Connecting to the MCP server and using its tools in a LangGraph agent
- **Two-way Integration**: Demonstrates both directions of the LangChain ↔ MCP bridge
- **Custom Endpoints**: Support for any OpenAI-compatible API (Ollama, LM Studio, Together AI, Groq, etc.)

## 📖 Detailed Analysis of `run_example()` Function

### 🎯 Function Purpose
This function is the main execution function of the entire quickstart example, demonstrating how to use LangChain MCP Adapters to integrate MCP tools into LangGraph agents.

### 🔄 Execution Flow

#### 1. Initialization and Welcome Message (Lines 62-63)
```python
print("🚀 Starting LangChain MCP Adapters Quickstart Example")
print("=" * 60)
```
- Displays a welcome message when the program starts executing

#### 2. API Configuration Check (Lines 65-77)
```python
if not os.getenv("OPENAI_API_KEY"):
    print("⚠️  Warning: OPENAI_API_KEY not found in environment variables")
    # Display configuration examples...
```
- Checks if the `OPENAI_API_KEY` environment variable is set
- If not set, displays warning message and configuration examples
- Supports multiple OpenAI-compatible endpoints (OpenAI, Ollama, LM Studio)

#### 3. Main Execution Logic (Lines 79-119)

**A. Create Agent and Client** (Lines 80-81)
```python
agent, client = await make_graph()
```
Calls the `make_graph()` function to create:
- MCP client (connects to the math server)
- LangGraph agent (integrates MCP tools and LLM)

**B. Prepare Test Questions** (Lines 83-89)
```python
test_questions = [
    "What is 15 + 27?",
    "Calculate 8 * 9 and then subtract 5", 
    "What is 2 to the power of 8?",
    "Divide 144 by 12"
]
```
Defines 4 math questions to test MCP tool functionality

**C. Execute Tests (if API Key exists)** (Lines 91-111)
```python
if os.getenv("OPENAI_API_KEY"):
    for question in test_questions:
        # Use agent streaming response
        async for chunk in agent.astream(...):
            # Handle response...
```

**Streaming Process Details:**
- Uses `agent.astream()` for asynchronous streaming communication
- Input message format: `{"messages": [("human", question)]}`
- Sets thread ID: `{"configurable": {"thread_id": "test"}}`
- Processes responses chunk by chunk, extracting the agent's final answer

**D. Resource Cleanup** (Lines 113-114)
```python
await client.close()
```
Closes the MCP client connection

#### 4. Error Handling (Lines 116-119)
```python
except Exception as e:
    print(f"❌ Error setting up the example: {str(e)}")
```
- Catches all exceptions and displays error messages
- Provides troubleshooting guidance

### 🔗 Relationship with Other Functions

```
main.py startup
    ↓
load_dotenv loads environment variables
    ↓
asyncio.run(main)
    ↓
run_example()
    ↓
make_graph()
    ├── MultiServerMCPClient creation
    ├── ChatOpenAI model creation
    └── create_react_agent creation
    ↓
Test question loop
    ↓
agent.astream streaming execution
    ↓
Display results
    ↓
client.close cleanup
```

### 🎯 Core Concepts Demonstrated

1. **MCP Tool Integration**: Shows how to integrate MCP server tools into LangChain
2. **Streaming Conversation**: Uses asynchronous streaming to communicate with AI agents
3. **Error Handling**: Gracefully handles configuration errors and runtime errors
4. **Multi-endpoint Support**: Supports various OpenAI-compatible API endpoints

This function is a complete demonstration of the LangChain ↔ MCP bridge functionality, showcasing the complete workflow from connecting to MCP servers to conversing with AI agents.

## Project Structure

```
lanchang_mcp/
├── README.md              # This file (English)
├── README_ZHTW.md         # Chinese (Traditional) documentation
├── GITHUB_SETUP.md        # GitHub SSH setup guide
├── pyproject.toml         # Project configuration and dependencies
├── requirements.txt       # Python dependencies (legacy)
├── .env.example          # Environment variables template
├── .gitignore            # Git ignore file (protects credentials)
├── langgraph.json        # LangGraph configuration
├── setup.py              # Interactive setup script
├── math_server.py        # MCP server with math tools
└── main.py              # Main application using MCP tools
```

## Setup Instructions

### 1. Install Dependencies (using uv)

```bash
uv sync
```

*Or with pip:*
```bash
pip install -r requirements.txt
```

### 2. Configure Your API Endpoint

**Option A: Interactive Setup (Recommended)**

Run the interactive setup script:

```bash
uv run python setup.py
```

This will guide you through configuring your preferred OpenAI-compatible endpoint:
- OpenAI (official)
- Ollama (local)
- LM Studio (local) 
- Together AI
- Groq
- Custom endpoint

**Option B: Manual Setup**

Copy the environment template:

```bash
cp .env.example .env
```

Edit `.env` with your configuration:

```bash
# For OpenAI
OPENAI_API_KEY=sk-your_api_key_here
OPENAI_BASE_URL=https://api.openai.com/v1
OPENAI_MODEL=gpt-4o-mini

# For Ollama (local)
OPENAI_API_KEY=ollama
OPENAI_BASE_URL=http://localhost:11434/v1
OPENAI_MODEL=llama3.2

# For LM Studio (local)
OPENAI_API_KEY=lm-studio
OPENAI_BASE_URL=http://localhost:1234/v1
OPENAI_MODEL=your-local-model

# For Together AI
OPENAI_API_KEY=your_together_api_key
OPENAI_BASE_URL=https://api.together.xyz/v1
OPENAI_MODEL=meta-llama/Meta-Llama-3.1-8B-Instruct-Turbo

# For Groq
OPENAI_API_KEY=gsk_your_groq_api_key
OPENAI_BASE_URL=https://api.groq.com/openai/v1
OPENAI_MODEL=llama-3.1-8b-instant
```

### 3. Run the Example

```bash
uv run python main.py
```

*Or with activated environment:*
```bash
python main.py
```

## 🛡️ Security Notes

### Protecting API Keys and Sensitive Information

1. **Use .env files**: All sensitive information is stored in `.env` files
2. **.gitignore protection**: `.env` files are added to `.gitignore` and won't be pushed to GitHub
3. **Example files**: `.env.example` provides configuration templates but contains no real credentials
4. **Environment variable checks**: The program checks if necessary environment variables are set

### Git Security Checklist

- ✅ `.gitignore` created and includes `.env`
- ✅ `.env.example` contains only examples, no real credentials  
- ✅ All sensitive information loaded through environment variables
- ✅ No hardcoded API keys or passwords in code

### Recommended Git Workflow

```bash
# Initialize git (if needed)
git init

# Check if .gitignore is working properly
git status  # .env should not appear in the list of files to be committed

# Safe commit
git add .
git commit -m "Add LangChain MCP Adapters quickstart example"

# Push to remote repository (credentials won't be pushed)
git remote add origin <your-repo-url>
git push -u origin main
```

This ensures your API keys and other sensitive information won't accidentally leak to GitHub.

## What Happens When You Run It

1. **MCP Server Creation**: The math server (`math_server.py`) provides these tools:
   - `add(a, b)` - Add two numbers
   - `subtract(a, b)` - Subtract b from a
   - `multiply(a, b)` - Multiply two numbers
   - `divide(a, b)` - Divide a by b
   - `power(base, exponent)` - Raise base to the power of exponent

2. **Agent Creation**: The main application creates a LangGraph agent that can use these math tools

3. **Testing**: The agent answers various math questions using the MCP tools

## Example Output

```
🚀 Starting LangChain MCP Adapters Quickstart Example
============================================================
Available tools: ['add', 'subtract', 'multiply', 'divide', 'power']
🔧 Model Configuration:
   Base URL: http://localhost:11434/v1
   Model: llama3.2
   API Key: ✅ Set

🤖 Testing the agent with math questions:

❓ Question: What is 15 + 27?
🤖 Answer: 15 + 27 = 42
----------------------------------------
❓ Question: Calculate 8 * 9 and then subtract 5
🤖 Answer: 8 * 9 = 72, then 72 - 5 = 67
----------------------------------------
```

## Documentation

- **English**: This file (README.md)
- **中文 (Traditional Chinese)**: [README_ZHTW.md](README_ZHTW.md)
- **GitHub Setup**: [GITHUB_SETUP.md](GITHUB_SETUP.md)
- **Project Summary**: [QUICKSTART_SUMMARY.md](QUICKSTART_SUMMARY.md)