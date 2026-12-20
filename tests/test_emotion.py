import pytest
from socialmirror.emotion import analyze_emotion
from socialmirror.exceptions import ModelServiceError

class FakeGateway:
    def classify_emotion(self, text):
        return [{"label": "joy", "score": 0.9}, {"label": "sadness", "score": 0.1}]

def test_emotion_top_label():
    assert analyze_emotion("Great news!", FakeGateway())["label"] == "joy"

def test_emotion_score():
    assert analyze_emotion("Great news!", FakeGateway())["score"] == 0.9

def test_empty_emotion_response_rejected():
    class Empty:
        def classify_emotion(self, text): return []
    with pytest.raises(ModelServiceError): analyze_emotion("hello", Empty())

def test_nested_emotion_response():
    class Nested:
        def classify_emotion(self, text):
            return [[{"label": "anger", "score": 0.8}]]
    assert analyze_emotion("hello", Nested())["label"] == "anger"
