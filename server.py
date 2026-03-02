from mcp.server.fastmcp import FastMCP

# Initialize your server
mcp = FastMCP("mcp-server")


# --- TOOLS (actions the AI can call) ---

@mcp.tool()
def add(a: float, b: float) -> float:
    """Add two numbers together."""
    return a + b


@mcp.tool()
def multiply(a: float, b: float) -> float:
    """Multiply two numbers together."""
    return a * b


@mcp.tool()
def search_notes(query: str) -> str:
    """Search through notes for a given query."""
    # Simple example — in real life, this could hit a database
    notes = [
        "Team meeting at 3pm on Tuesday",
        "Buy groceries: milk, eggs, bread",
        "Project deadline is March 15",
        "Call dentist to reschedule appointment",
    ]
    matches = [n for n in notes if query.lower() in n.lower()]
    if matches:
        return "\n".join(matches)
    return "No matching notes found."


# --- RESOURCES (read-only data the AI can access) ---

@mcp.resource("notes://all")
def get_all_notes() -> str:
    """Get all available notes."""
    notes = [
        "Team meeting at 3pm on Tuesday",
        "Buy groceries: milk, eggs, bread",
        "Project deadline is March 15",
        "Call dentist to reschedule appointment",
    ]
    return "\n".join(notes)


# --- PROMPTS (reusable templates) ---

@mcp.prompt()
def summarize_notes() -> str:
    """Create a prompt to summarize all notes."""
    return "Please read all available notes and provide a concise summary organized by category (work, personal, errands)."


# Run the server
if __name__ == "__main__":
    mcp.run()