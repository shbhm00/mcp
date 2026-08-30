from mcp.server.fastmcp import FastMCP
from pydantic import BaseModel,ValidationError
from typing import List

mcp= FastMCP("schema-validation-demo")

class Task(BaseModel):
    id:int
    title:str
    priority:str

class TaskList(BaseModel):
    tasks:List[Task]


#valid resource

@mcp.resource("tasks://list")
def list_tasks() -> TaskList:
    data={
        "tasks":[
            {"id":1,"title":"Task 1","priority":"High"},
            {"id":2,"title":"Task 2","priority":"Medium"},
            {"id":3,"title":"Task 3","priority":"Low"}
        ]
    }
    validated=TaskList.model_validate(data)
    return validated.model_dump()

@mcp.resource("tasks://broken")
def list_broken_tasks() -> TaskList:
    data={
        "tasks":[
            {"id":"hello","title":"Task 1","priority":"High"},
            {"id":"world","title":"Task 2","priority":"Medium"},
            {"id":"foo","title":"Task 3","priority":"Low"}
        ]
    }
    validated=TaskList.model_validate(data)
    return validated.model_dump()
if __name__ == "__main__":
    mcp.run()