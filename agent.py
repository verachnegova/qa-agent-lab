# ask_model(text): takes a string, returns the model's reply as a string
# 1. load the API key from .env
# 2. if the key is absent: raise an error "API key is absent"
# 3. create a client with the key
# 4. send a request: model name, max_tokens, and the text as a user message
# 5. take the text of the reply from the response and return it
# Wrong key and lost connection: not checked by hand, the SDK raises its own errors

import os

import anthropic
from anthropic.types import MessageParam, UserMessageParam
from dotenv import load_dotenv


def ask_model(text: str) -> str:
    """Send text to the model and return the text of its reply."""
    load_dotenv()
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        raise ValueError("ANTHROPIC_API_KEY is not set in .env")

    client = anthropic.Anthropic(api_key=api_key)
    messages: list[MessageParam] = [UserMessageParam(role="user", content=text)]
    message = client.messages.create(
        model="claude-haiku-5-5",
        max_tokens=1000,
        messages=messages,
    )
    return message.content[0].text