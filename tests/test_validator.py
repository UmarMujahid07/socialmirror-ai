import pytest
from socialmirror.validator import validate_message, validate_style
from socialmirror.exceptions import InputValidationError

def test_trim_message():
    assert validate_message("  hello  ") == "hello"

def test_empty_message_rejected():
    with pytest.raises(InputValidationError): validate_message("   ")

def test_non_string_rejected():
    with pytest.raises(InputValidationError): validate_message(None)

def test_message_at_limit():
    assert len(validate_message("a" * 1000)) == 1000

def test_message_over_limit_rejected():
    with pytest.raises(InputValidationError): validate_message("a" * 1001)

def test_custom_limit():
    assert validate_message("hello", 5) == "hello"

def test_invalid_max_length_zero():
    with pytest.raises(InputValidationError): validate_message("hello", 0)

def test_invalid_max_length_bool():
    with pytest.raises(InputValidationError): validate_message("hello", True)

def test_style_normalized():
    assert validate_style(" FRIENDLY ") == "friendly"

def test_all_supported_styles():
    for style in ("professional", "friendly", "diplomatic"):
        assert validate_style(style) == style

def test_invalid_style_rejected():
    with pytest.raises(InputValidationError): validate_style("angry")

def test_non_string_style_rejected():
    with pytest.raises(InputValidationError): validate_style(None)
