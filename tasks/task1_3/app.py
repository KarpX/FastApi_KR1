from fastapi import FastAPI

my_app = FastAPI()

@my_app.post("/calculate")
async def root(num1 : int, num2 : int):
    return {"result" : num1 + num2}