from fastapi import FastAPI

from tasks.task2_1.models import Feedback

my_app = FastAPI()

feedbacks = []

@my_app.post("/feedback")
async def feedback(feedback: Feedback):
    new_feedback = Feedback(
        name=feedback.name,
        message=feedback.message
    )

    feedbacks.append(new_feedback)
    return {"message" : f"Feedback received. Thank you, {feedback.name}"}