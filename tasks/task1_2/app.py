from fastapi import FastAPI
from starlette.responses import FileResponse

my_app = FastAPI()

@my_app.get("/")
async def root():
    return FileResponse(path="./task1_2/index.html")