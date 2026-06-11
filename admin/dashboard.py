from fastapi import APIRouter, Request, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from database.db import get_db_connection

router = APIRouter()
templates = Jinja2Templates(directory="templates")

@router.get("/dashboard", response_class=HTMLResponse)
async def admin_dashboard(request: Request):
    user = request.cookies.get("session_user")
    
    if not user:
        return HTMLResponse("Unauthorized", status_code=401)
        
    # VULNERABILITY_ID: ACCESS_001
    # Missing Authorization: We only check if the user is logged in, not if they actually have admin privileges.
    # The 'is_admin' cookie or proper database check is missing here before showing the dashboard.
    
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) as count FROM users")
    user_count = cursor.fetchone()['count']
    
    cursor.execute("SELECT COUNT(*) as count FROM comments")
    comment_count = cursor.fetchone()['count']
    conn.close()
    
    return templates.TemplateResponse("dashboard.html", {
        "request": request, 
        "user": user,
        "user_count": user_count,
        "comment_count": comment_count
    })
