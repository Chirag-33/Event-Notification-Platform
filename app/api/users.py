from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from datetime import timedelta
from fastapi.responses import HTMLResponse
from app.database.session import get_db
from app.models.user import UserDB
from app.schemas.user import UserCreate, UserResponse, UserLogin
from app.core.security import hash_password, verify_password, create_access_token, create_refresh_token
from fastapi.templating import Jinja2Templates
router = APIRouter(prefix="/users", tags=['Users'])

templates = Jinja2Templates(directory="app/static")

# ----------------------------
# Create a new user
# ----------------------------
@router.post('signup', response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    existing_user = db.query(UserDB).filter(UserDB.email == user.email).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")

    db_user = UserDB(
        email=user.email,
        hashed_password=hash_password(user.password)
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    return db_user

# ----------------------------
# Login user and return JWT
# ----------------------------
from fastapi import Form, Request
from fastapi.responses import RedirectResponse

@router.post("/login", response_class=HTMLResponse)
def login_form(
    request: Request,
    email: str = Form(...),
    password: str = Form(...),
    db: Session = Depends(get_db)
):
    user = db.query(UserDB).filter(UserDB.email == email).first()

    if not user or not verify_password(password, user.hashed_password):
        return templates.TemplateResponse(
            "login.html",
            {
                "request": request,
                "error": "Invalid email or password" 
            },
            status_code=401
        )

    access_token = create_access_token(user.id)

    response = RedirectResponse(url="/users/dashboard", status_code=302)
    response.set_cookie(
        key="access_token",
        value=access_token,
        httponly=True
    )
    return response

# ----------------------------
# Get user by ID
# ----------------------------
@router.get("/{user_id}", response_model=UserResponse)
def get_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(UserDB).filter(UserDB.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail='User not found')
    return user

# ----------------------------
# List all users
# ----------------------------
@router.get("/", response_model=list[UserResponse])
def list_users(db: Session = Depends(get_db)):
    users = db.query(UserDB).all()
    return users
