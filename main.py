from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    message = 'Hello!'
    return {message}