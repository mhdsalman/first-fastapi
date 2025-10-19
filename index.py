from uuid import UUID, uuid4
from fastapi import FastAPI, HTTPException
from models import Gender, Role, User, UserUpdate
from typing import List

app = FastAPI()

db: List[User] = [
    User(
        id=UUID('a33c78e5-454a-4fdc-8433-b3c8a310ee35'),
        first_name="John",
        middle_name="Doe",
        last_name="Doeeeee",
        gender=Gender.male,
        roles=[Role.admin, Role.user]
    ),
    User(
        id=UUID('0b4d87a7-b5d3-48e9-959e-dc2fd02a201a'),
        first_name="Alex",
        middle_name="Doe",
        last_name="Doeeeee",
        gender=Gender.male,
        roles=[Role.student]
    ),
]

@app.get("/")
async def root():
    return {"message": "Hello World"}

@app.get("/api/v1/users")
async def get_users():
    return db

@app.post("/api/v1/users")
async def create_user(user: User):
    db.append(user)
    return user

@app.delete("/api/v1/users/{user_id}")
async def delete_user(user_id: UUID):
    for user in db:
        if user.id == user_id:
            db.remove(user)
            return {"message": "User deleted"}
        raise HTTPException(status_code=404, detail="User not found")
    
@app.put("/api/v1/users/{user_id}")
async def update_user(user_id: UUID, user_update: UserUpdate):
    for user in db:
        if user.id == user_id:
            if user_update.first_name is not None:
                user.first_name = user_update.first_name
            if user_update.middle_name is not None:
                user.middle_name = user_update.middle_name
            if user_update.last_name is not None:
                user.last_name = user_update.last_name
            if user_update.roles is not None:
                user.roles = user_update.roles
            return user
        raise HTTPException(status_code=404, detail="User not found")