import pytest
from socialmirror.service import analyze_message, create_rewrite, explain_perception
from socialmirror.exceptions import InputValidationError

class FakeGateway:
    def classify_emotion(self, text):
        return [{"label": "joy", "score": 0.91}]
    def classify_style(self, text, labels):
        return {"labels": ["friendly", "professional"], "scores": [0.8, 0.2]}
    def generate(self, prompt, max_new_tokens):
        return "Hello, could you please help?"

def test_analyze_message_returns_all_fields():
    result = analyze_message("Hello!", FakeGateway())
    assert {"original", "emotion", "communication_style", "perception"} <= result.keys()

def test_analyze_message_trims_original():
    assert analyze_message("  Hello! ", FakeGateway())["original"] == "Hello!"

def test_analyze_message_rejects_empty():
    with pytest.raises(InputValidationError): analyze_message(" ", FakeGateway())

def test_rewrite_result_fields():
    result = create_rewrite("Help me", "friendly", FakeGateway())
    assert result["style"] == "friendly"
    assert result["rewritten"]

def test_rewrite_rejects_invalid_style():
    with pytest.raises(InputValidationError):
        create_rewrite("Help me", "aggressive", FakeGateway())

def test_perception_is_cautious():
    text = explain_perception({"label": "joy"}, {"label": "friendly"})
    assert "might interpret" in text
    assert "not a fact" in text
