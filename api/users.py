from fastapi import APIRouter, Request, Query
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from database.db import get_db_connection

router = APIRouter()
templates = Jinja2Templates(directory="templates")

@router.get("/users/search", response_class=HTMLResponse)
async def search_users(request: Request, q: str = Query("")):
    conn = get_db_connection()
    cursor = conn.cursor()
    users = []
    
    if q:
        # VULNERABILITY_ID: SQLI_001
        # SQL Injection: Direct string formatting into the query for searching users.
        query = f"SELECT username, is_admin FROM users WHERE username LIKE '%{q}%'"
        try:
            cursor.execute(query)
            users = cursor.fetchall()
        except Exception as e:
            # We can expose the error for easier exploitation in a demo
            return templates.TemplateResponse("search.html", {"request": request, "q": q, "users": [], "error": str(e)})
            
    conn.close()
    
    return templates.TemplateResponse("search.html", {"request": request, "q": q, "users": users})
