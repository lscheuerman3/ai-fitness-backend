from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from openai import OpenAI
import os

app = FastAPI()

# Create OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

class WorkoutRequest(BaseModel):
    goal: str
    equipment: list[str]
    duration: int

@app.get("/")
def root():
    return {"message": "AI Fitness Backend is running!"}

@app.post("/generate_workout")
async def generate_workout(request: WorkoutRequest):
    try:
        prompt = f"Create a {request.duration}-minute workout for {request.goal} using {', '.join(request.equipment)}."

        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}]
        )

        return {"workout": response.choices[0].message.content}

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating workout: {str(e)}")
