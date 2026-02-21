import os
from fastapi import FastAPI
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "hello, world"}

@app.get("/secret")
def read_secret():
    return {"secret": os.getenv("SECRET") or "NO_SECRET_FOUND"}