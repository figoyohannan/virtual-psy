from flask import Flask, render_template, request, jsonify
import subprocess

app = Flask(__name__)

# --------- OLLAMA RESPONSE FUNCTION ----------
def get_ai_response(user_text):
    prompt = f"""
You are a kind and supportive virtual psychotherapist.
User says: "{user_text}"
Respond empathetically in 3–4 sentences.
"""

    try:
        result = subprocess.run(
            ["ollama", "run", "phi"],  # change to llama3 if RAM allows
            input=prompt,
            text=True,
            capture_output=True,
            encoding="utf-8",
            timeout=60
        )
        return result.stdout.strip()
    except Exception as e:
        return "I am here to listen. Please try again."

# --------- HOME PAGE ----------
@app.route("/")
def index():
    return render_template("index.html")

# --------- EMOTION + AI ----------
@app.route("/api/detect_emotion", methods=["POST"])
def detect_emotion():
    text = request.form.get("text", "").lower()

    # Phase-1 simple emotion detection
    emotion = "neutral"
    if any(word in text for word in ["sad", "depressed", "cry", "lonely"]):
        emotion = "sad"
    elif any(word in text for word in ["happy", "good", "great", "excited"]):
        emotion = "happy"
    elif any(word in text for word in ["angry", "mad", "furious"]):
        emotion = "angry"
    elif any(word in text for word in ["anxious", "stress", "worried"]):
        emotion = "anxious"

    ai_reply = get_ai_response(text)

    return jsonify({
        "emotion": emotion,
        "reply": ai_reply
    })

# --------- RUN SERVER ----------
if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
