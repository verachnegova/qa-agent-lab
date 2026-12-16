import os

import anthropic
from anthropic.types import MessageParam, TextBlock, UserMessageParam
from dotenv import load_dotenv

from reader import read_requirement

DEFAULT_PROMPT_PATH = "prompts/analyze_v1.md"


def ask_model(text: str, system: str | None = None) -> str:
    """Send text to the model and return the text of its reply.

    If system is given, it is sent as the instruction for the model.
    """
    load_dotenv()
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        raise ValueError("ANTHROPIC_API_KEY is not set in .env")

    client = anthropic.Anthropic(api_key=api_key)
    messages: list[MessageParam] = [UserMessageParam(role="user", content=text)]

    if system:
        message = client.messages.create(
            model="claude-haiku-5-5",
            max_tokens=8000,
            system=system,
            messages=messages,
        )
    else:
        message = client.messages.create(
            model="claude-haiku-5-5",
            max_tokens=8000,
            messages=messages,
        )

    text_parts = [block.text for block in message.content if isinstance(block, TextBlock)]
    if not text_parts:
        raise ValueError("The model reply has no text block")
    return "".join(text_parts)


def analyze_requirement(requirement_path: str, prompt_path: str = DEFAULT_PROMPT_PATH) -> str:
    """Analyze a requirement file using the instruction from the prompt file."""
    prompt_text = read_requirement(prompt_path)
    requirement_text = read_requirement(requirement_path)
    return ask_model(requirement_text, system=prompt_text)
