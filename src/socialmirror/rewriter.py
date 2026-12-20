from .validator import validate_style
from .exceptions import ModelServiceError

STYLE_INSTRUCTIONS = {
    "professional": "Rewrite the message in a clear, respectful, professional tone.",
    "friendly": "Rewrite the message in a warm, natural, friendly tone.",
    "diplomatic": "Rewrite the message in a tactful, calm, diplomatic tone.",
}

def build_rewrite_prompt(message: str, style: str) -> str:
    style = validate_style(style)
    return (
        "Rewrite the message below. preserve its original meaning, facts, requests, "
        "and intent. Do not add promises or new information. Return only the rewritten "
        "message.\nInstruction: " + STYLE_INSTRUCTIONS[style] +
        "\nMessage: " + message + "\nRewritten message:"
    )

def rewrite_message(message: str, style: str, gateway) -> str:
    """Generate a rewrite; reject empty model output."""
    prompt = build_rewrite_prompt(message, style)
    output = gateway.generate(prompt, max_new_tokens=160)
    rewritten = str(output).strip().strip('"')
    if not rewritten:
        raise ModelServiceError("The rewrite model returned an empty response.")
    return rewritten
