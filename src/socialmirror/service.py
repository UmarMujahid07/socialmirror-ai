from .validator import validate_message, validate_style
from .emotion import analyze_emotion
from .analyzer import analyze_communication_style
from .rewriter import rewrite_message

def explain_perception(emotion: dict, style: dict) -> str:
    """Produce a cautious, non-diagnostic explanation of possible reception."""
    emotion_name = emotion["label"].replace("_", " ")
    style_name = style["label"].replace("_", " ")
    return (
        f"The models detected a {emotion_name} emotional signal and estimated the "
        f"communication style as {style_name}. A reader might interpret the message "
        "in that way, but actual reactions depend on context, relationship, and wording. "
        "This is an automated estimate, not a fact about the sender or recipient."
    )

def analyze_message(message: str, gateway, max_length: int = 1000) -> dict:
    clean = validate_message(message, max_length)
    emotion = analyze_emotion(clean, gateway)
    style = analyze_communication_style(clean, gateway)
    return {
        "original": clean,
        "emotion": emotion,
        "communication_style": style,
        "perception": explain_perception(emotion, style),
    }

def create_rewrite(message: str, style: str, gateway, max_length: int = 1000) -> dict:
    clean = validate_message(message, max_length)
    clean_style = validate_style(style)
    rewritten = rewrite_message(clean, clean_style, gateway)
    return {"original": clean, "style": clean_style, "rewritten": rewritten}
