import os
from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

app = FastAPI()

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

templates = Jinja2Templates(directory="templates")

# Initialize OpenAI client
api_key = os.getenv("OPENAI_API_KEY")
if not api_key or api_key == "your_api_key_here":
    print("⚠️  WARNING: OPENAI_API_KEY not set or invalid in .env file")
    client = None
else:
    client = OpenAI(api_key=api_key)

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/generate")
async def generate(topic: str = Form(...)):
    try:
        if not client:
            return {
                "success": False,
                "error": "OpenAI API key not configured. Please set OPENAI_API_KEY in .env file."
            }
        
        if not topic or topic.strip() == "":
            return {
                "success": False,
                "error": "Please enter a topic"
            }
        
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "Generate detailed study notes on the given topic. Use clear formatting with headers, bullet points, and key concepts."},
                {"role": "user", "content": f"Generate comprehensive study notes for: {topic}"}
            ]
        )

        notes = response.choices[0].message.content
        return {
            "success": True,
            "notes": notes
        }
    
    except Exception as e:
        print(f"Error generating notes: {str(e)}")
        return {
            "success": False,
            "error": f"Error generating notes: {str(e)}"
        }
