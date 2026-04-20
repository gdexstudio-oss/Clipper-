from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"status": "working"}

@app.post("/clip")
def clip():
    return {"message": "received"}
