from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from api.v1.todos import router as todo_router
from api.v1.auth import router as auth_router
from core.exceptions import TodoNotFoundException
from db.database import engine
from db.base import Base
from db import models  # noqa: F401 - Import models to register them with Base
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Todo API", version="1.0.0")
app.include_router(todo_router)
app.include_router(auth_router)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Allows all origins (for development purposes)
    allow_credentials=True,
    allow_methods=["*"], # Allows GET, POST, PUT, DELETE, etc.
    allow_headers=["*"], # Allows all headers
)

@app.on_event("startup")
async def on_startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

@app.on_event("shutdown")
async def on_shutdown():
    await engine.dispose()

@app.exception_handler(TodoNotFoundException)
async def todo_not_found_handler(request: Request, exc: TodoNotFoundException):
    return JSONResponse(
        status_code=404,
        content="Todo not found!"
    )

@app.get("/")
async def read_root():
    return {"ok": True}
