from fastapi import FastAPI

import models
from database import engine,Base
from router import router

from database import engine, SessionLocal, Base

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title = "Student Record API",
    description = "API to manage student record",
    version = "1.0.0"
)



@app.get("/",description = "Welcome page of Student records API.")
def home():
    return {"message": "Welcome to Student Records API"}

app.include_router(router)