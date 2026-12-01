import os
from pathlib import Path

from dotenv import load_dotenv

from utils.calculator import add_numbers, subtract_numbers

PROJECT_ROOT = Path(__file__).resolve().parent.parent
load_dotenv(PROJECT_ROOT / ".env")


def load_system_prompt():
    """Load the system prompt from the project root."""
    prompt_path = PROJECT_ROOT / "prompt.txt"
    try:
        return prompt_path.read_text(encoding="utf-8").strip()
    except FileNotFoundError as error:
        raise FileNotFoundError(
            "The calculator system prompt was not found at {}".format(prompt_path)
        ) from error


def get_system_prompt():
    """Return the calculator assistant system prompt."""
    return load_system_prompt()


SYSTEM_PROMPT = get_system_prompt()

# Keep the scaffold's original mock helper names available to callers.
add_numbers_mock = add_numbers
subtract_numbers_mock = subtract_numbers


def get_api_key(explicit_api_key=None):
    """Resolve the API key from an explicit argument or supported environment names."""
    return explicit_api_key or os.getenv("GEMINI_API_KEY") 


def get_model_name():
    """Return the configured Gemini model, or the requested default model."""
    return os.getenv("GEMINI_MODEL") or "gemini-3.1-flash-lite"
