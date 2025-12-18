from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel



app = FastAPI()

@app.get("/")
def root():
    return {"message": "Backend is running"}

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class Answer(BaseModel):
    text: str

@app.post("/check")
def check_answer(answer: Answer):
    text = answer.text.strip()
    length = len(text.split())

    score = 0
    feedback = []

    if length >= 20:
        score += 4
    else:
        feedback.append("Try to add more details.")

    action_words = ["developed", "built", "designed", "implemented", "created"]
    if any(word in text.lower() for word in action_words):
        score += 3
    else:
        feedback.append("Use action words like developed, built, designed.")

    if "html" in text.lower() or "css" in text.lower() or "python" in text.lower():
        score += 3
    else:
        feedback.append("Mention relevant technologies used.")

    return {
        "score": score,
        "feedback": feedback if feedback else ["Good structured answer!"]
    }
