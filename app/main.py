from fastapi import FastAPI
from app.database import Base, engine
from app import users, money, auth

app = FastAPI(
    title="Bank API",
    description="Simple banking backend built with FastAPI",
    version="1.0.0"
)

Base.metadata.create_all(bind=engine)

@app.get("/")
def home():
    return {"message": "Bank API is running"}

app.include_router(users.router)
app.include_router(money.router)
app.include_router(auth.router)