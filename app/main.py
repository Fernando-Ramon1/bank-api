from fastapi import FastAPI

app = FastAPI(
    title="Bank API",
    description="Simple banking backend built with FastAPI",
    version="1.0.0"
)

@app.get("/")
def home():
    return {"message": "Bank API is running"}