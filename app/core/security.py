from passlib.context import CryptContext
from jose import jwt
from passlib.context import CryptContext
import uuid
import os 
from datetime import datetime,timedelta

SECRET_KEY = os.getenv("SECRET_KEY") 
ALGORITHM = os.getenv("ALGORHITM")
ACCESS_TOKEN_EXPIRE = os.getenv("ACCESS_TOKEN_EXPIRE_MINUTE")

pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)

def hash_password(password: str) -> str:
    # bcrypt hard limit
    return pwd_context.hash(password[:72])

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password[:72], hashed_password)

def create_access_token(user_id:int) -> int:
    payload = {
        'sub':str(user_id),
        'exp':datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE),
        'iat':datetime.utcnow()
    }
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)

def create_refresh_token() -> str:
    return str(uuid.uuid4)