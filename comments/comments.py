from fastapi import APIRouter, Form, Request, Response
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from database.db import get_db_connection

router = APIRouter()
templates = Jinja2Templates(directory="templates")

@router.get("/comments", response_class=HTMLResponse)
async def view_comments(request: Request):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT username, content FROM comments ORDER BY id DESC")
    comments = cursor.fetchall()
    conn.close()
    
    # VULNERABILITY_ID: XSS_001
    # Cross Site Scripting: The comments are passed to the template. In the template, we will explicitly render them without escaping.
    return templates.TemplateResponse("comments.html", {"request": request, "comments": comments})

@router.post("/comments")
async def post_comment(request: Request, content: str = Form(...)):
    user = request.cookies.get("session_user", "Anonymous")
    
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # We parameterize this one to keep the focus on XSS for this particular feature
    cursor.execute("INSERT INTO comments (username, content) VALUES (?, ?)", (user, content))
    conn.commit()
    conn.close()
    
    return RedirectResponse(url="/comments", status_code=302)
