from fastapi import FastAPI

app= FastAPI()

@app.get("/")
def testTodo():
    return {"message": "Hello World from FastAPI!"}