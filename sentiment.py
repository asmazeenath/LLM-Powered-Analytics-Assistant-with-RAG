from transformers import pipeline

# Load model once (global)
sentiment_model = pipeline("sentiment-analysis")

def analyze_sentiment(text):

    text = text.lower()

    if "bad" in text or "late" in text or "worst" in text:
        return "Negative"

    elif "good" in text or "excellent" in text:
        return "Positive"

    else:
        return "Neutral"