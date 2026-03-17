from fastapi import FastAPI, json
from pydantic import BaseModel, Field, EmailStr

app = FastAPI()

class UserCreate(BaseModel):
    name : str
    email : EmailStr
    age : int = Field(ge = 0)
    is_subscribed : bool | None

class Userout(BaseModel):
    name : str
    email : EmailStr
    age : int = Field(ge = 0)
    is_subscribed : bool | None
@app.post("/create_user")
async def createUser(user: UserCreate):
    userreq = {
        "username" : user.name,
        "email" :user.email,
        "age" : user.age,
        "is_subscribed" : user.is_subscribed
    }
    return userreq

