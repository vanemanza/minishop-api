# app/main.py
from contextlib import asynccontextmanager
from typing import List
from fastapi import Depends, FastAPI
from sqlalchemy.orm import Session

from app.schemas import UserRead, UserCreateRequest
from .db import engine, get_db
from .models import Base, User


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    # Base.metadata.create_all(bind=engine)
    yield
    # Shutdown (if needed)


app = FastAPI(lifespan=lifespan)

@app.get("/health")
def health():
    return {"status": "okiwikiditi"}

@app.get("/users",
response_model=List[UserRead])
def listUsers(db: Session = Depends(get_db)) -> List[UserRead]:    
    return db.query(User).all()

@app.post("/users", response_model=UserRead)
def create_user(user: UserCreateRequest, db: Session = Depends(get_db)) -> UserRead:
    db_user = User(email=user.email, password=user.password)   # type: ignore
    db.add(db_user)
    db.commit()
    db.refresh(db_user) # type: ignore
    return db_user
