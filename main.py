from fastapi import FastAPI
from models import User , Role , Gender
from typing import List
from uuid import UUID,uuid4
app = FastAPI()


db: List[User] = [
    User(
        id = UUID("0cb4d5b4-da06-4488-9db4-b61c9bca8cee") ,
        first_name ="Jamila",
        last_name = "Ahmed",
        gender = Gender.female,
        roles = [Role.student]  
    ),
    User(
        id = UUID("ad390b07-9534-48a2-8895-6192c0f95386"),
        first_name ="Alex",
        last_name = "Jones",
        gender = Gender.male,
        roles = [Role.admin, Role.user]
        
    )
]
@app.get("/")
async def root():
    return {"Hello":"World"}

@app.get("/api/v1/users")
async def fetch_users():
    return db

@app.post("/api/v1/users")
async def register_user(user : User) :
    db.append(user)
    return {"id": user.id}