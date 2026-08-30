from fastmcp import FastMCP

mcp= FastMCP("demo-1-mcp-server")

@mcp.tool

def add(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b 
# Define a Resource that exposes some data
# Resources are read-only and can be used by the agent to get information about the world
@mcp.resource("notes://list")
def list_notes() -> list:
    """List all notes."""
    return ["Note 1: MCP server demo", "Note 2: This server will be used later by a Claude Agent", "Note 3: Replace this with your real data source"]


@mcp.tool
def analyse_task(description:str,priority:int)->str:
    summary=description.strip().capitalize()
    priority_level=(
"High" if priority>=7 else "Medium" if priority>=4 else "Low"
    )
    return {
        "original":description,
        "summary":summary,
        "priority_level":priority_level
    }


# A paramerized resource that takes a note ID and returns the note content
@mcp.resource("notes://{note_id}")
def get_note(note_id: int) -> str:
    """Get a note by ID."""
    notes = {
        1: "Note 1: MCP server demo",
        2: "Note 2: This server will be used later by a Claude Agent",
        3: "Note 3: Replace this with your real data source"
    }
    return notes.get(note_id, "Note not found")


if __name__ == "__main__":
    mcp.run()