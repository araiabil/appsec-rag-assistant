from openai import OpenAI

from src.config import LLM_API_KEY, LLM_BASE_URL, LLM_MODEL

# Works with any OpenAI-compatible provider: Ollama, Groq, Gemini, OpenRouter.
client = OpenAI(base_url=LLM_BASE_URL, api_key=LLM_API_KEY)


def chat(messages: list[dict], temperature: float = 0.2) -> str:
    """Simple request-response call to the LLM."""
    response = client.chat.completions.create(
        model=LLM_MODEL,
        messages=messages,
        temperature=temperature,
    )
    return response.choices[0].message.content


if __name__ == "__main__":
    print(f"Model: {LLM_MODEL} @ {LLM_BASE_URL}")
    print(chat([{"role": "user", "content": "Say hello in one sentence."}]))
