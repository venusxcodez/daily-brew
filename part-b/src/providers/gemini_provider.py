import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import types

ROOT_ENV_PATH = Path(__file__).resolve().parent.parent.parent.parent / ".env"
GEMINI_MODEL = "gemini-2.5-flash"


def generate_gemini_response(system_prompt, user_question):
    """Call the explicitly configured Gemini Flash model and return (text, input_tokens, output_tokens)."""
    load_dotenv(dotenv_path=ROOT_ENV_PATH)
    api_key = os.getenv("GEMINI_API_KEY", "").strip()
    if not api_key:
        raise ValueError("GEMINI_API_KEY is not set in the root .env file.")

    client = genai.Client(api_key=api_key)
    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=user_question,
        config=types.GenerateContentConfig(
            system_instruction=system_prompt,
        ),
    )

    answer_text = (response.text or "").strip()
    usage = response.usage_metadata
    if usage is None or usage.prompt_token_count is None or usage.candidates_token_count is None:
        raise RuntimeError("Gemini response did not include token usage metadata.")

    return answer_text, usage.prompt_token_count, usage.candidates_token_count
