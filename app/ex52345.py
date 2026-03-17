from email.policy import default
from datetime import datetime, timezone
from fastapi import HTTPException
import uuid, time
from fastapi import FastAPI, Response, Cookie, Request, Header
from pydantic import BaseModel, Field
from itsdangerous import URLSafeTimedSerializer, BadSignature
app = FastAPI()
SECRET_KEY = "supersecretkey123"
serializer = URLSafeTimedSerializer(SECRET_KEY)

class User(BaseModel):
    name : str = Header(...)
    password : str = Header(...)

users = [{"username" : "user", "password" : "123"}]

class CommonHeaders(BaseModel):
    User_Agent : str
    Accept_language : str

@app.get("/login")
async def login(data: User, response : Response ):
    for user in users :
        if user["name"] == data.name and user["password"] == data.password:
            user_id = str(uuid.uuid4())
            session_token = serializer.dumps({ "user_id" : user_id, "create_at" : time.time()})
            response.set_cookie(
                key = "session_token",
                httponly = True,
                value = session_token,
                max_age = 300
            )
            return {"message": "Вход выполнен, токен в куке"}
    raise HTTPException(status_code=401, detail={"message": "Unauthorized"})

@app.get("/profile")
async def tokenextract(response : Response, session_token : str | None = Cookie(default = None)):
    if not session_token:
        raise HTTPException(status_code=401, detail="Куки нет.")
    try:
        extracts = serializer.loads(session_token)
        age =  time.time() - extracts["create_at"]
        maxage = 300
        updateage = 180
        if age > maxage :
            raise HTTPException(status_code = 401, detail = "session expired")
        if age < updateage:
            return {"user_id" : extracts["user_id"]}
        if  age > updateage:

            session_token = serializer.dumps({"user_id": extracts["user_id"], "create_at": time.time()})
            response.set_cookie(
                key="session_token",
                httponly=True,
                value=session_token,
                max_age=300
            )
            return {"message" : "Токен обновлен"}


    except BadSignature:
        raise HTTPException(status_code=401, detail={"message": "Unauthorized"})

@app.get("/headers")
async def ExtractHeaders( request : Request):
    useragent = request.headers.get("User-Agent")
    language = request.headers.get("Accept-Language")
    if useragent == None  or language == None:
        raise HTTPException(status_code = 400, detail = "Missing required headers")
    return {"User-Agent" : useragent, "Accept-language" : language}

@app.get("/headersv2")
async def ExtractHeaders(headers : CommonHeaders):
    return headers

@app.get("/info")
async  def ExtractInfo(response : Response, headers : CommonHeaders):
    now_utc = datetime.now(timezone.utc)
    response.headers["X-Server-time"] = now_utc.isoformat()
    return headers, {"message" : "Добро пожаловать, ваши заголовки успешно обработаны."}

