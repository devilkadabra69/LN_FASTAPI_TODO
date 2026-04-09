from fastapi import FastAPI,Depends,HTTPException
from TodoModel import Base,TODO
from TodoSchema import BaseTodo
from db import engine,sessionLocale
from sqlalchemy.orm import Session as DBSession
from sqlalchemy import select
from contextlib import asynccontextmanager
from typing import Annotated

@asynccontextmanager
async def app_lifespan(app:FastAPI):
    try:
        print('App is starting...')
        yield
        print('App is closing...')
    except:
        pass

def get_db():
    db = sessionLocale()
    try:
        yield db
    finally:
        db.close()

app = FastAPI()

#Base.metadata.create_all(bind=engine)

# -------------------- CREATE --------------------
@app.post("/todo", status_code=201)
async def create_todo(todo: BaseTodo, db: Annotated[DBSession,Depends(get_db)]):
    todo_model = TODO(**todo.model_dump())

    db.add(todo_model)
    db.commit()
    db.refresh(todo_model)

    return {"detail": "Inserted Todo Successfully", "data": todo_model}

# -------------------- GET ALL --------------------
@app.get("/todos")
async def get_all_todos(db: Annotated[DBSession,Depends(get_db)]):
    stmt = select(TODO)
    todos = db.execute(stmt).scalars().all()
    return {"data": todos}

# -------------------- GET BY ID --------------------
@app.get("/todo/{todo_id}")
async def get_todo_by_todoId(todo_id: int, db: Annotated[DBSession,Depends(get_db)]):
    todo = db.get(TODO, todo_id)

    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")

    return {"data": todo}

# -------------------- UPDATE --------------------
@app.put("/todo/{todo_id}")
async def update_todo_by_todoId(todo_id: int, updated_todo: BaseTodo, db: Annotated[DBSession,Depends(get_db)]):
    todo = db.get(TODO, todo_id)

    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")

    for key, value in updated_todo.model_dump().items():
        setattr(todo, key, value)

    db.commit()
    db.refresh(todo)

    return {"detail": "Updated successfully", "data": todo}

# -------------------- DELETE --------------------
@app.delete("/todo/{todo_id}")
async def delete_todo_by_todoId(todo_id: int, db: Annotated[DBSession,Depends(get_db)]):
    todo = db.get(TODO, todo_id)

    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")

    db.delete(todo)
    db.commit()

    return {"detail": "Deleted successfully"}