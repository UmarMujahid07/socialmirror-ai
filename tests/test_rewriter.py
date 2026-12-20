import pytest
from socialmirror.rewriter import build_rewrite_prompt, rewrite_message
from socialmirror.exceptions import InputValidationError, ModelServiceError

class FakeGateway:
    def generate(self, prompt, max_new_tokens):
        assert "preserve its original meaning" in prompt
        return "Could you please send the report?"

def test_prompt_includes_message():
    assert "Hello there" in build_rewrite_prompt("Hello there", "friendly")

def test_prompt_includes_style_instruction():
    assert "professional tone" in build_rewrite_prompt("Hi", "professional")

def test_invalid_style_rejected():
    with pytest.raises(InputValidationError): build_rewrite_prompt("Hi", "rude")

def test_rewrite_returns_text():
    assert rewrite_message("Send report", "professional", FakeGateway()).startswith("Could")

def test_empty_generation_rejected():
    class Empty:
        def generate(self, prompt, max_new_tokens): return " "
    with pytest.raises(ModelServiceError):
        rewrite_message("Hi", "friendly", Empty())
