from fastmcp import FastMCP

mcp= FastMCP("demo-1-mcp-server")

@mcp.tool

# Define a Resource that exposes some data
# Resources are read-only and can be used by the agent to get information about the world
@mcp.resource("docs://list")
def list_docs():
    return [
        {"id": 1, "title": "Document 1", "content": "This is the content of document 1."},
        {"id": 2, "title": "Document 2", "content": "This is the content of document 2."},
        {"id": 3, "title": "Document 3", "content": "This is the content of document 3."}
    ]

@mcp.resource("docs://{doc_id}")
def get_doc(doc_id: int):
    return {
        "id": doc_id,
        "content": f"This is the content of document {doc_id}."
    }

@mcp.resource("mcp://inspector")
def insector():
    return {
       "server":mcp.name,
       "resources":[
           "docs://list",
           "docs://{doc_id}"
           "mcp://inspector"
       ]
    }


if __name__ == "__main__":
    mcp.run()