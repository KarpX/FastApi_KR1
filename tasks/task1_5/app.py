from fastapi import FastAPI

from tasks.task1_5.models import User

my_app = FastAPI()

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