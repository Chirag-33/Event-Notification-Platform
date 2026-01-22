from fastapi import FastAPI
from app.database.session import engine
from app.database.base import Base
import app.models
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles

from app.api.users import router as user_router

app = FastAPI()

template = Jinja2Templates(directory='app/templates')
app.mount("/static", StaticFiles(directory="app/static"), name='static')


Base.metadata.create_all(bind=engine)

app.include_router(user_router)