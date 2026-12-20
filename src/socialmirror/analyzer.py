from .validator import COMMUNICATION_LABELS
from .exceptions import ModelServiceError

def analyze_communication_style(text: str, gateway):
    """Estimate the message's communication style using zero-shot classification."""
    result = gateway.classify_style(text, COMMUNICATION_LABELS)
    labels = getattr(result, "labels", None)
    scores = getattr(result, "scores", None)
    if labels is None and isinstance(result, dict):
        labels, scores = result.get("labels"), result.get("scores")
    if not labels or not scores or len(labels) != len(scores):
        raise ModelServiceError("The style model returned an unexpected response.")
    ranked = sorted(
        [{"label": str(label).lower(), "score": float(score)}
         for label, score in zip(labels, scores)],
        key=lambda item: item["score"], reverse=True
    )
    return {"label": ranked[0]["label"], "score": ranked[0]["score"], "scores": ranked}
