"""Interactive command-line multi-model chat backend."""
import time
from config import load_settings, MAX_MESSAGE_CHARS
from conversation import Conversation
from providers import create_provider, ProviderError
from errors import classify_provider_error

def estimate_cost(input_tokens: int, output_tokens: int,
                  input_price_per_million: float = 0.25,
                  output_price_per_million: float = 1.00) -> float:
    """Hypothetical example prices in USD per 1M tokens, not a quote."""
    if input_tokens < 0 or output_tokens < 0:
        raise ValueError("Token counts cannot be negative.")
    return (input_tokens * input_price_per_million +
            output_tokens * output_price_per_million) / 1_000_000

def validate_prompt(prompt: str) -> str:
    if not prompt.strip():
        raise ValueError("Message cannot be blank.")
    if len(prompt) > MAX_MESSAGE_CHARS:
        raise ValueError(f"Message is too long (maximum {MAX_MESSAGE_CHARS} characters).")
    return prompt.strip()

def run_chat():
    settings = load_settings()
    conversation = Conversation()
    print("Multi-Model AI Chat Backend")
    print(f"Execution mode: {settings.mode}")
    print("Choose provider: mock / openai / gemini")
    provider_name = input("Provider: ").strip().lower()
    try:
        provider = create_provider(provider_name, settings.mode, settings)
    except (ValueError, RuntimeError) as exc:
        print(f"Configuration error: {exc}")
        return

    print("Type /exit to quit.")
    while True:
        try:
            prompt = input("You: ")
        except (EOFError, KeyboardInterrupt):
            print("\\nGoodbye!")
            break
        if prompt.strip().lower() == "/exit":
            print("Goodbye!")
            break
        try:
            prompt = validate_prompt(prompt)
            started = time.perf_counter()
            result = provider.send(prompt)
            latency_ms = (time.perf_counter() - started) * 1000
            text = result["text"]
            print(f"Assistant: {text if text else '[Empty response]'}")
            conversation.add_turn(prompt, text)
            print(f"[status={result['status']}, latency={latency_ms:.1f} ms]")
            tokens_in = max(1, len(prompt.split()))
            tokens_out = max(1, len(text.split()))
            print(f"[example estimated cost=${estimate_cost(tokens_in, tokens_out):.8f} USD; hypothetical rates]")
        except ValueError as exc:
            print(f"Input error: {exc}")
        except ProviderError as exc:
            print(f"Provider error: {exc}")
        except Exception as exc:
            print(f"Temporary/provider failure: {exc}")
            print(classify_provider_error(getattr(exc, "status_code", 0)))

if __name__ == "__main__":
    run_chat()
