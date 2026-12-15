import os
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

ROOT_ENV_PATH = Path(__file__).resolve().parent.parent.parent.parent / ".env"
OPENROUTER_BASE_URL = "https://openrouter.ai/api/v1"
OPENROUTER_MODEL = "google/gemma-4-26b-a4b-it:free"


def validate_free_model(model_id):
    """Refuse to send a request unless the model ID explicitly ends with ':free'."""
    if not model_id or not model_id.endswith(":free") or model_id == "openrouter/free":
        raise ValueError(
            f"Refusing to call non-free or auto-routed model '{model_id}'. "
            "Model ID must explicitly end with ':free'."
        )


def generate_openrouter_response(system_prompt, user_question):
    """Call the explicitly configured free OpenRouter Gemma model and return (text, input_tokens, output_tokens)."""
    validate_free_model(OPENROUTER_MODEL)

    load_dotenv(dotenv_path=ROOT_ENV_PATH)
    api_key = os.getenv("OPENROUTER_API_KEY", "").strip()
    if not api_key:
        raise ValueError("OPENROUTER_API_KEY is not set in the root .env file.")

    client = OpenAI(
        api_key=api_key,
        base_url=OPENROUTER_BASE_URL,
        max_retries=0,
    )
    response = client.chat.completions.create(
        model=OPENROUTER_MODEL,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_question},
        ],
    )

    if not response.choices or response.choices[0].message is None:
        raise RuntimeError("OpenRouter response did not include a message choice.")

    answer_text = (response.choices[0].message.content or "").strip()
    usage = response.usage
    if usage is None or usage.prompt_tokens is None or usage.completion_tokens is None:
        raise RuntimeError("OpenRouter response did not include token usage metadata.")

    return answer_text, usage.prompt_tokens, usage.completion_tokens
