SUGGESTION_MAP = {
    "joy": [
        {"title": "Enjoy the moment", "body": "Take a moment to appreciate what made you happy."},
        {"title": "Share positivity", "body": "Spread your happiness by talking to someone you trust."}
    ],
    "sadness": [
        {"title": "You are not alone", "body": "Try talking to someone or doing a small activity you enjoy."},
        {"title": "Be kind to yourself", "body": "It’s okay to feel sad sometimes. Take things slowly."}
    ],
    "anger": [
        {"title": "Pause and breathe", "body": "Take deep breaths to calm your mind."},
        {"title": "Release energy", "body": "A short walk or exercise can help reduce anger."}
    ],
    "fear": [
        {"title": "Ground yourself", "body": "Focus on what you can see and hear around you."},
        {"title": "Think rationally", "body": "Ask yourself if the fear is real or imagined."}
    ],
    "surprise": [
        {"title": "Reflect calmly", "body": "Think about whether the surprise is positive or negative."}
    ],
    "disgust": [
        {"title": "Create distance", "body": "Step away from the situation if possible."}
    ],
    "neutral": [
        {"title": "Self-check", "body": "Notice how you are feeling and take a short break if needed."}
    ]
}

def get_suggestions(emotion_label):
    label = (emotion_label or "neutral").lower()
    return SUGGESTION_MAP.get(label, SUGGESTION_MAP["neutral"])
