import os
from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

app = FastAPI()
templates = Jinja2Templates(directory="templates")

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request, "notes": None})

@app.post("/generate", response_class=HTMLResponse)
async def generate(request: Request, topic: str = Form(...)):

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "Generate short simple study notes."},
            {"role": "user", "content": topic}
        ]
    )

    notes = response.choices[0].message.content

    return templates.TemplateResponse("index.html", {
        "request": request,
        "notes": notes
    })
