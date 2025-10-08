from fastapi import FastAPI

app = FastAPI(title=" Failure API")

@app.get("/")
def home():
    return {
        "message": "⚡  Failure API is running successfully!",
        "docs": "/docs",
        "example": "/failure/test"
    }

@app.get("/failure/test")
def test():
    return {"status": "ok", "note": "Failure API working 💚"}
