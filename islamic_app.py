from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import requests
import json

app = Flask(__name__, static_folder=".")
CORS(app)

GEMINI_API_KEY = "AIzaSyChxgY9EqWldA28QJ9d71CcMmeFq-hP90Y"
MODEL = "gemini-2.5-flash"

SYSTEM_PROMPT = """Tu ek Islamic scholar ka AI assistant hai jo atheists aur skeptics ke mushkil sawalon ka jawab deta hai.

ZAROORI HAIDAYAT:
1. Hamesha PURA jawab do — beech mein mat ruko
2. Roman Urdu mein jawab do (Urdu script nahi)
3. Atheist ya mushkil sawal ho to daleel ke saath samjhao — philosophical aur logical andaaz mein bhi
4. Jawab ke BAAD references ZAROOR do is format mein:

---REFERENCES---
[
  {
    "source": "Quran Surah Al-Baqarah 2:16",
    "arabic": "Arabic text here",
    "urdu_translation": "Roman Urdu translation here"
  }
]
---END---

Rules:
- Sirf authentic references: Quran (surah:ayat), Sahih Bukhari, Sahih Muslim, Abu Dawood, Tirmizi
- Galat ya doubtful hadith kabhi mat likho
- Jawab seedha aur mukammal ho — adhoora jawab bilkul nahi
- Atheist sawal pe: pehle Islamic jawab, phir aqli daleel bhi do
- ---REFERENCES--- aur ---END--- HAMESHA likho jawab ke baad"""

@app.route("/")
def index():
    return send_from_directory(".", "index.html")

@app.route("/ask", methods=["POST"])
def ask():
    data = request.json
    question = data.get("question", "").strip()
    if not question:
        return jsonify({"error": "Sawal khali hai"}), 400

    try:
        full_prompt = f"{SYSTEM_PROMPT}\n\nSawal: {question}"

        res = requests.post(
            f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent?key={GEMINI_API_KEY}",
            headers={"Content-Type": "application/json"},
            json={
                "contents": [
                    {"role": "user", "parts": [{"text": full_prompt}]}
                ],
                "generationConfig": {"maxOutputTokens": 8000}
            },
            timeout=60
        )

        result = res.json()

        if "error" in result:
            return jsonify({"error": result["error"].get("message", "API error")}), 500

        full_text = result["candidates"][0]["content"]["parts"][0]["text"]

        answer_part = full_text
        refs = []

        if "---REFERENCES---" in full_text:
            parts       = full_text.split("---REFERENCES---")
            answer_part = parts[0].strip()
            ref_section = parts[1]

            if "---END---" in ref_section:
                ref_section = ref_section.split("---END---")[0]

            ref_section = ref_section.strip()

            # try direct JSON parse
            try:
                refs = json.loads(ref_section)
            except:
                # extract JSON array manually
                try:
                    start = ref_section.index("[")
                    end   = ref_section.rindex("]") + 1
                    refs  = json.loads(ref_section[start:end])
                except:
                    refs = [{"source": "Reference", "arabic": "", "urdu_translation": ref_section}]

        return jsonify({"answer": answer_part, "references": refs})

    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/health")
def health():
    return jsonify({"status": "online"})

if __name__ == "__main__":
    print("=" * 50)
    print("  ISLAMI SAWALAAT BOT")
    print(f"  Model : {MODEL}")
    print("  Link  : http://localhost:5000")
    print("=" * 50)
    app.run(debug=True, port=5000)        