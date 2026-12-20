from .exceptions import ModelServiceError

def analyze_emotion(text: str, gateway):
    """Return the highest-scoring emotion and all model scores."""
    results = gateway.classify_emotion(text)
    if not results:
        raise ModelServiceError("The emotion model returned no results.")
    # Hugging Face text-classification may return a list or a list of lists.
    if isinstance(results, list) and results and isinstance(results[0], list):
        results = results[0]
    best = max(results, key=lambda item: float(item.get("score", 0)))
    return {
        "label": str(best.get("label", "unknown")).lower(),
        "score": float(best.get("score", 0)),
        "scores": [
            {"label": str(item.get("label", "unknown")).lower(),
             "score": float(item.get("score", 0))}
            for item in results
        ],
    }
