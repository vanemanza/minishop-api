from pydantic import BaseModel

class UserCreateRequest(BaseModel):
    email: str
    password: str

class UserRead(BaseModel):
    id: int
    email: str

    class Config:
        from_attributes = True  # Muy importante para que FastAPI pueda devolver objetos ORM como JSON
