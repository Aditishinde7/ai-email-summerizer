from fastapi import FastAPI, UploadFile, File
from pydantic import BaseModel
import openai
from utils import *

app = FastAPI()

openai.api_key = "YOUR_API_KEY"

class EmailRequest(BaseModel):
    content: str
    length: str = "medium"

def generate_ai_response(prompt):
    response = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.5
    )
    return response['choices'][0]['message']['content']

@app.post("/summarize")
async def summarize_email(req: EmailRequest):

    cleaned = clean_email(req.content)

    prompt = f"""
    Analyze the email and provide:
    1. Summary ({req.length})
    2. Key Points
    3. Action Items
    4. Suggested Subject Line
    5. Keywords

    Email:
    {cleaned}
    """

    ai_output = generate_ai_response(prompt)

    entities = extract_entities(cleaned)
    sentiment = sentiment_analysis(cleaned)
    priority = detect_priority(cleaned)
    tasks = extract_tasks(cleaned)

    return {
        "ai_output": ai_output,
        "entities": entities,
        "sentiment": sentiment,
        "priority": priority,
        "tasks": tasks
    }

@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    content = await file.read()
    return {"content": content.decode("utf-8")}