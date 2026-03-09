from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Python app deployed via GitHub Actions"}