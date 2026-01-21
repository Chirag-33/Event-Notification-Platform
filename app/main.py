from fastapi import FastAPI
from app.database.session import engine
from app.database.base import Base
import app.models

from app.api.users import router as user_router

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(user_router)