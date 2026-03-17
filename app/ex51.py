from fastapi import HTTPException
import uuid
from fastapi import FastAPI, Response, Cookie
from pydantic import BaseModel, Field
from itsdangerous import URLSafeTimedSerializer, BadSignature
app = FastAPI()
SECRET_KEY = "supersecretkey123"
serializer = URLSafeTimedSerializer(SECRET_KEY)

class User(BaseModel):
    name : str
    password : str

users = [{"username" : "user", "password" : "123"}]

@app.get("/login")
async def login(name : str, password : str, response : Response ):
    for user in users :
        if user["name"] == name and user["password"] == password:
            session_id = str(uuid.uuid4())
            session_token = serializer.dumps({"username" : name, "session_id" : session_id})
            response.set_cookie(
                key = "session_token",
                httponly = True,
                value = token
            )
            return {"message": "Вход выполнен, токен в куке"}


@app.get("/user")
async def userextract(session_token : str | None = Cookie(default = None)):
    if not session_token:
        raise HTTPException(status_code = 401, detail = "Куки нет.")

    try:
        data = serializer.loads(session_token)
        return {"username": data["username"], "session_id": data["session_id"]}
    except BadSignature:
        raise HTTPException(status_code = 401, detail = "Куки некорректен.")


