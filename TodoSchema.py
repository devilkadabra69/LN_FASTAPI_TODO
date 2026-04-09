from pydantic import BaseModel

class BaseTodo(BaseModel):
    title:str
    desc:str
    priority:int = 0
    is_complete:bool = False