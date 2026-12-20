import pytest
from socialmirror.analyzer import analyze_communication_style
from socialmirror.exceptions import ModelServiceError

class FakeGateway:
    def classify_style(self, text, labels):
        return {"labels": ["friendly", "aggressive"], "scores": [0.8, 0.2]}

def test_style_top_label():
    assert analyze_communication_style("Hi!", FakeGateway())["label"] == "friendly"

def test_style_scores_sorted():
    result = analyze_communication_style("Hi!", FakeGateway())
    assert result["scores"][0]["score"] >= result["scores"][1]["score"]

def test_style_invalid_response():
    class Bad:
        def classify_style(self, text, labels): return {"labels": [], "scores": []}
    with pytest.raises(ModelServiceError):
        analyze_communication_style("Hi!", Bad())

def test_candidate_labels_passed():
    class Check:
        def classify_style(self, text, labels):
            assert "aggressive" in labels
            return {"labels": ["aggressive"], "scores": [1.0]}
    assert analyze_communication_style("Stop!", Check())["label"] == "aggressive"
