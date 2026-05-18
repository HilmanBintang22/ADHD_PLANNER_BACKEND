from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import HTTPBearer
from pydantic import BaseModel
from jose import jwt
from datetime import datetime, timedelta
from firebase_config import db

app = FastAPI(
    title="Smart ADHD Daily Planner API",
    version="1.0"
)

SECRET_KEY = "adhdplannersecret"
ALGORITHM = "HS256"

security = HTTPBearer()


class User(BaseModel):
    username: str
    password: str


class Task(BaseModel):
    title: str
    time: str
    status: str


# Generate JWT
def create_token(data: dict):
    expire = datetime.utcnow() + timedelta(hours=1)

    data.update({
        "exp": expire
    })

    return jwt.encode(
        data,
        SECRET_KEY,
        algorithm=ALGORITHM
    )


# Verifikasi JWT
def verify_token(token=Depends(security)):
    try:
        payload = jwt.decode(
            token.credentials,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )
        return payload

    except:
        raise HTTPException(
            status_code=401,
            detail="Token tidak valid"
        )


@app.get("/")
def home():
    return {
        "message":"API Running"
    }


# LOGIN
@app.post("/login")
def login(user: User):

    # login sederhana untuk demo UTS
    if user.username=="admin" and user.password=="123":

        token=create_token({
            "username":user.username
        })

        return {
            "access_token":token
        }

    raise HTTPException(
        status_code=401,
        detail="Username atau password salah"
    )


# CREATE
@app.post("/api/tasks")
def create_task(
    task: Task,
    user=Depends(verify_token)
):

    doc=db.collection("tasks").document()

    doc.set(task.model_dump())

    return {
        "message":"Task berhasil ditambahkan"
    }


# READ
@app.get("/api/tasks")
def get_tasks(
    user=Depends(verify_token)
):

    docs=db.collection("tasks").stream()

    data=[]

    for doc in docs:

        item=doc.to_dict()
        item["id"]=doc.id

        data.append(item)

    return data


# UPDATE
@app.put("/api/tasks/{task_id}")
def update_task(
    task_id:str,
    task:Task,
    user=Depends(verify_token)
):

    db.collection(
        "tasks"
    ).document(task_id).update(
        task.model_dump()
    )

    return {
        "message":"Task berhasil diupdate"
    }


# DELETE
@app.delete("/api/tasks/{task_id}")
def delete_task(
    task_id:str,
    user=Depends(verify_token)
):

    db.collection(
        "tasks"
    ).document(task_id).delete()

    return {
        "message":"Task berhasil dihapus"
    }