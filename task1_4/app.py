from starlette.responses import JSONResponse

from fastapi import FastAPI

from task1_4.models import User

user = User(
    id=1,
    name="Максим Карпеев"
)

my_app = FastAPI()

@my_app.get("/users", response_model=User)
async def root():
    return user