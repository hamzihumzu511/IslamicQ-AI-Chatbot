# 🕌 IslamicQ AI — Islami Sawalaat Chatbot

An AI-powered Islamic Q&A chatbot that answers theological and philosophical questions in Roman Urdu. Built for answering tough questions from atheists and skeptics with logical + Islamic reasoning.

---

## ✨ Features

| Feature | Description |
|---|---|
| 🧠 **AI-Powered Answers** | Gemini 2.5 Flash powered responses |
| 📖 **Authentic References** | Quran, Sahih Bukhari, Sahih Muslim, Abu Dawood, Tirmizi |
| 🗣️ **Roman Urdu** | Replies in Roman Urdu — easy to read for Pakistani users |
| ⚖️ **Logical + Islamic** | Philosophical & aqli daleel alongside Islamic answer |
| 📋 **Structured References** | References returned as parsed JSON with Arabic + translation |
| 🚫 **No Weak Hadith** | Only authentic sources — doubtful hadith never included |

---

## 🛠️ Tech Stack

- **Backend:** Python 3, Flask, Flask-CORS
- **AI:** Google Gemini 2.5 Flash API
- **Frontend:** HTML5, CSS3, Vanilla JavaScript
- **Editor:** VS Code

---

## 📁 Project Structure

```
islamicq-ai/
├── app.py              # Flask backend + Gemini integration
├── index.html          # Frontend UI
├── requirements.txt    # Python dependencies
└── README.md           # This file
```

---

## 🚀 Setup & Installation

### Step 1 — Clone the Project
```bash
git clone https://github.com/yourusername/islamicq-ai.git
cd islamicq-ai
```

### Step 2 — Create Virtual Environment
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

### Step 3 — Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4 — Add Your Gemini API Key
Get a free key from [Google AI Studio](https://aistudio.google.com)

Open `app.py` and replace:
```python
GEMINI_API_KEY = "YOUR_GEMINI_API_KEY_HERE"
```

### Step 5 — Run
```bash
python app.py
```

Open browser: `http://localhost:5000`

---

## 🎮 How to Use

1. Type your Islamic question in the input box
2. Click **"Poocho"** or press `Enter`
3. Get a full answer in Roman Urdu
4. Scroll down to see Quran/Hadith references with Arabic text and translation

---

## 📊 Response Format

Every answer includes:
- **Main Answer** — Roman Urdu explanation with logical reasoning
- **References** — Authentic Quran ayaat or Hadith in JSON format:

```json
[
  {
    "source": "Quran Surah Al-Baqarah 2:16",
    "arabic": "Arabic text",
    "urdu_translation": "Roman Urdu translation"
  }
]
```

---

## ⚠️ Requirements

```
flask
flask-cors
requests
```

---

## 🐛 Troubleshooting

| Problem | Solution |
|---|---|
| API error | Check your Gemini API key in `app.py` |
| Cannot connect | Make sure `python app.py` is running |
| Port 5000 busy | Change `port=5000` to `port=5001` in `app.py` |
| Blank page | Open DevTools (`F12`) → Console for errors |

---

## ⚠️ Disclaimer

This bot provides general Islamic information. For fatwa or official rulings, always consult a qualified Islamic scholar.

---

## 👤 Author

Built with ❤️ using Python + Google Gemini AI
