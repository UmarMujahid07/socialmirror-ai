class SocialMirrorError(Exception):
    """Base exception for expected application errors."""


class InputValidationError(SocialMirrorError):
    """Raised when user input does not meet application requirements."""


class ModelServiceError(SocialMirrorError):
    """Raised when a hosted Hugging Face model cannot be called."""
