# 🎓 AI Study Generator

An intelligent study notes generator powered by FastAPI and OpenAI. Generate comprehensive study notes on any topic with just one click!

## ✨ Features

- 🤖 AI-powered study note generation using OpenAI GPT-4
- 📱 Clean, modern web interface
- ⚡ Fast and responsive backend
- 🔒 Secure API key management

## 📋 Project Structure

```
ai-study-project/
├── backend/
│   ├── main.py                 # FastAPI application
│   ├── templates/
│   │   └── index.html         # Frontend UI
│   ├── .env                   # API configuration (create from .env.example)
│   ├── .env.example           # Example environment variables
│   ├── .gitignore             # Git ignore rules
│   └── venv/                  # Virtual environment
```

## 🚀 Quick Start

### Prerequisites
- Python 3.10+
- OpenAI API key (free or paid)

### Installation & Setup

**Step 1 — Clone the Repository**
```bash
git clone https://github.com/amritsingh00/animlearn.git
cd ai-study-project/backend
```

**Step 2 — Create Virtual Environment**
```bash
python -m venv venv
venv\Scripts\activate
```

**Step 3 — Install Dependencies**
```bash
pip install -r requirements.txt
```

**Step 4 — Configure OpenAI API Key**

1. Go to https://platform.openai.com/api-keys
2. Click "Create new secret key"
3. Copy the key
4. Copy `.env.example` to `.env`:
   ```bash
   copy .env.example .env
   ```
5. Open `.env` and replace `sk_test_your_actual_api_key_here` with your real API key

**Step 5 — Start the Server**
```bash
uvicorn main:app --reload
```

You should see:
```
Uvicorn running on http://127.0.0.1:8000
Press CTRL+C to quit
```

**Step 6 — Open in Browser**
```
http://127.0.0.1:8000
```

## 📖 Usage

1. Enter a study topic in the input field
2. Click "Generate Study Notes"
3. Wait for AI to generate comprehensive notes
4. Review and use the generated study material

## 🔑 Getting OpenAI API Key

1. Visit: https://platform.openai.com/api-keys
2. Sign up or log in to your OpenAI account
3. Click "Create new secret key"
4. Copy the key (it starts with `sk_test_` or similar)
5. Paste it in your `.env` file
6. Save and restart the server

## 🛠️ Troubleshooting

### Error: Missing OPENAI_API_KEY
- Make sure `.env` file exists in `backend/` folder
- Verify the API key is correct and not a placeholder
- Restart the server after updating `.env`

### Error: ModuleNotFoundError
- Ensure virtual environment is activated
- Run: `pip install -r requirements.txt`

### Port 8000 Already in Use
- Change port: `uvicorn main:app --reload --port 8001`
- Then visit: `http://127.0.0.1:8001`

## 📦 Dependencies

- FastAPI - Web framework
- Uvicorn - ASGI server
- OpenAI - AI API client
- python-dotenv - Environment variables
- Jinja2 - Template engine

## 📝 License

MIT License - Feel free to use this project!

## 🤝 Contributing

Contributions are welcome! Feel free to submit issues and pull requests.

---

**Created with ❤️ for students and learners**
