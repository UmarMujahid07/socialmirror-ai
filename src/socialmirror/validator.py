from .exceptions import InputValidationError

DEFAULT_MAX_LENGTH = 1000
SUPPORTED_STYLES = ("professional", "friendly", "diplomatic")
COMMUNICATION_LABELS = ("professional", "friendly", "aggressive", "diplomatic")


def validate_message(message: str, max_length: int = DEFAULT_MAX_LENGTH) -> str:
    """Return trimmed message or raise InputValidationError.

    Preconditions: message is a string; max_length is a positive integer.
    Postcondition: returned value is non-empty and no longer than max_length.
    """
    if not isinstance(message, str):
        raise InputValidationError("Message must be text.")
    if isinstance(max_length, bool) or not isinstance(max_length, int) or max_length < 1:
        raise InputValidationError("Maximum length must be a positive integer.")
    cleaned = message.strip()
    if not cleaned:
        raise InputValidationError("Please enter a message.")
    if len(cleaned) > max_length:
        raise InputValidationError(
            f"Message is too long ({len(cleaned)} characters). Maximum is {max_length}."
        )
    return cleaned


def validate_style(style: str) -> str:
    """Normalize and validate a requested rewrite style."""
    if not isinstance(style, str):
        raise InputValidationError("Please select a valid rewrite style.")
    cleaned = style.strip().lower()
    if cleaned not in SUPPORTED_STYLES:
        raise InputValidationError(
            "Unsupported style. Choose professional, friendly, or diplomatic."
        )
    return cleaned
