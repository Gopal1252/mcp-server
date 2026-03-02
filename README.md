# Useless mcp-server

MCP (Model Context Protocol) is an open standard introduced by Anthropic in November 2024 that standardizes how AI systems like LLMs integrate with external tools, data sources, and APIs.


Instead of building custom connectors for every AI tool + service combination, MCP reduces the integration problem from N×M to N+M — a service builds one MCP server, and any AI tool supporting MCP can connect to it.

Core Concepts
MCP has three primitives your server can expose:

Tools — Actions the AI can call (like functions). E.g., create_github_issue, query_database.
Resources — Read-only structured data sources that provide context.
Prompts — Pre-crafted templates that shape AI behavior for specific tasks.

The protocol uses JSON-RPC 2.0 messages for communication between clients (AI apps) and servers (your services). 


### Step 1 : Project Setup

```bash
# Install uv (if you don't have it)
curl -LsSf https://astral.sh/uv/install.sh | sh

# Create your project
uv init mcp-server
cd mcp-server

# Set up virtual environment
uv venv
source .venv/bin/activate   
# On Windows: .venv\Scripts\activate

# Install the MCP SDK
uv add mcp
```

### Step 2 : Create your server.py

### Step 3 : Test it

```bash
# Run with the MCP Inspector (browser-based debugger)
mcp dev server.py

# Or run directly
uv run server.py
```

### Step 4 : Connect to Claude Desktop
Add this to your claude_desktop_config.json:
```json
{
  "mcpServers": {
    "mcp-server": {
      "command": "uv",
      "args": ["--directory", "/FULL/PATH/TO/mcp-server", "run", "server.py"]
    }
  }
}
```
Restart Claude Desktop, and you'll see your tools available!

### MCP in nutshell

- MCP is essentially a standardized API protocol designed specifically for LLMs to consume — instead of every AI app inventing its own way to talk to tools, everyone speaks the same language.

- The key differences from a regular REST API are subtle but important:

    1. Discovery — with a normal API, you read docs and hardcode endpoints. With MCP, the AI client asks the server "what can you do?" and gets back a list of tools, resources, and prompts automatically. The LLM then decides which to call based on the user's intent.
    
    2. Semantics over structure — regular APIs are designed for developers to read. MCP tool descriptions are written for an LLM to understand. That's why your docstrings matter so much — they're basically prompts.
    
    3. Bidirectional — unlike REST where the client always initiates, MCP supports the server notifying the client too (like "hey, my available tools just changed").
    
    4. Transport-agnostic — REST is locked to HTTP. MCP can run over stdio (local pipes), HTTP/SSE, or WebSockets. That's why your local server works with Claude Desktop through stdin/stdout without a web server.
    
    5. If you strip away the terminology, it's "a way to expose functions and data to an AI, with a standard for how the AI discovers and calls them." The rest is details.