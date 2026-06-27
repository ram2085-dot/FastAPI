from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Hello from FastAPI!"}

@app.get('/about')
def about():
    return{'message':'learning multiple call definition'}