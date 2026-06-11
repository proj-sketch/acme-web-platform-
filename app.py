from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse
import os
import uvicorn

from database.db import init_db
from auth import login
from admin import dashboard
from api import users
from comments import comments
from config.settings import settings

app = FastAPI(title="Acme Web Platform")

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# Initialize database
init_db()

# Include routers
app.include_router(login.router)
app.include_router(dashboard.router)
app.include_router(users.router)
app.include_router(comments.router)

@app.get("/")
async def root(request: Request):
    user = request.cookies.get("session_user")
    if user:
        return RedirectResponse(url="/dashboard")
    return RedirectResponse(url="/login")

if __name__ == "__main__":
    uvicorn.run("app:app", host="127.0.0.1", port=8000, reload=True)
