from fastapi import FastAPI
from starlette.responses import FileResponse

from app.models import User, Feedback

my_app = FastAPI()

@my_app.get("/")
async def root():
    return FileResponse(path="./app/index.html")

@my_app.post("/calculate")
async def root(num1 : int, num2 : int):
    return {"result" : num1 + num2}

@my_app.post("/user")
async def root(name : str, age : int):
    new_user = User(
        name=name,
        age=age
    )

    return {
        "name" : new_user.name,
        "age" : new_user.age,
        "is_adult" : (new_user.age >= 18)
    }

feedbacks = []

@my_app.post("/feedback")
async def feedback(feedback: Feedback):
    new_feedback = Feedback(
        name=feedback.name,
        message=feedback.message
    )

    feedbacks.append(new_feedback)
    return {"message" : f"Feedback received. Thank you, {feedback.name}"}