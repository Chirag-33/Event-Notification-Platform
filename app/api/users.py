from fastapi import APIRouter, Depends, HTTPException,status
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.models.user import UserDB
from app.schemas.user import UserCreate,UserResponse
from app.core.security import hash_password, verify_password

router =  APIRouter(prefix="/users", tags=['Users'])

@router.post('/', response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_user(
    user:UserCreate,
    db:Session = Depends(get_db)
):
    existing_user = db.query(UserDB).filter(UserDB.email == user.email).first()
    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )
    
    db_user = UserDB(
        email = user.email,
        hashed_password = hash_password(user.password)
    )
    
    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    return db_user

from app.core.security import verify_password
from app.schemas.user import UserLogin

@router.post("/login", status_code=status.HTTP_200_OK)
def login(
    user: UserCreate,
    db: Session = Depends(get_db)
):
    db_user = db.query(UserDB)\
        .filter(UserDB.email == user.email)\
        .first()

    if not db_user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )

    if not verify_password(user.password, db_user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )

    return {"message": "Login successful"}

    
@router.get("/{user_id}", response_model=UserResponse)
def get_user(
    user_id:int,
    db:Session = Depends(get_db)

):
    
    user = db.query(UserDB).filter(UserDB.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail='User not found')
    return user


@router.get("/", response_model=list[UserResponse])
def list_users(
    db:Session = Depends(get_db)
):
    users = db.query(UserDB).all()
    return users

