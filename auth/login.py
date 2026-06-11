from fastapi import APIRouter, Form, Request, Response
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from database.db import get_db_connection

router = APIRouter()
templates = Jinja2Templates(directory="templates")

@router.get("/login", response_class=HTMLResponse)
async def login_page(request: Request):
    return templates.TemplateResponse("login.html", {"request": request})

@router.post("/login")
async def login(request: Request, response: Response, username: str = Form(...), password: str = Form(...)):
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # VULNERABILITY_ID: SQLI_001
    # SQL Injection: User input is directly concatenated into the SQL query without parameterization.
    query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
    
    try:
        cursor.execute(query)
        user = cursor.fetchone()
    except Exception as e:
        return templates.TemplateResponse("login.html", {"request": request, "error": f"Database error: {str(e)}"})
    finally:
        conn.close()

    # VULNERABILITY_ID: AUTH_001
    # Weak Authentication: Passwords are stored in plaintext and no strong hashing or salting is used. 
    # Session management is also weak (just setting a plain cookie).
    if user:
        resp = RedirectResponse(url="/dashboard", status_code=302)
        resp.set_cookie(key="session_user", value=user['username'])
        resp.set_cookie(key="is_admin", value=str(user['is_admin']))
        return resp
    else:
        return templates.TemplateResponse("login.html", {"request": request, "error": "Invalid credentials"})

@router.get("/logout")
async def logout():
    resp = RedirectResponse(url="/", status_code=302)
    resp.delete_cookie("session_user")
    resp.delete_cookie("is_admin")
    return resp
