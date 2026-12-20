"""Thin adapter around Hugging Face hosted inference.

No PyTorch/Transformers installation is needed on the local computer.
Set HF_TOKEN in the environment or enter it in the app. The token is used
for requests only and is not saved by this application.
"""
from huggingface_hub import InferenceClient
from .exceptions import ModelServiceError

EMOTION_MODEL = "j-hartmann/emotion-english-distilroberta-base"
STYLE_MODEL = "cross-encoder/nli-deberta-v3-small"
REWRITE_MODEL = "google/flan-t5-small"


class HuggingFaceGateway:
    def __init__(self, token: str):
        if not token or not token.strip():
            raise ModelServiceError("A Hugging Face access token is required.")
        self.client = InferenceClient(token=token.strip())

    def classify_emotion(self, text: str):
        try:
            return self.client.text_classification(text, model=EMOTION_MODEL)
        except Exception as exc:
            raise ModelServiceError(
                "Emotion model is unavailable. Check your token, internet connection, "
                "and model/provider availability."
            ) from exc

    def classify_style(self, text: str, labels):
        try:
            return self.client.zero_shot_classification(
                text, candidate_labels=list(labels), model=STYLE_MODEL
            )
        except Exception as exc:
            raise ModelServiceError(
                "Communication-style model is unavailable. Check model/provider availability."
            ) from exc

    def generate(self, prompt: str, max_new_tokens: int = 120):
        try:
            return self.client.text_generation(
                prompt,
                model=REWRITE_MODEL,
                max_new_tokens=max_new_tokens,
                do_sample=False,
                return_full_text=False,
            )
        except Exception as exc:
            raise ModelServiceError(
                "Rewrite model is unavailable. Check model/provider availability."
            ) from exc
