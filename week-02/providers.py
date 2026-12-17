"""Provider adapters. Mock mode works without network access or credentials."""
import json
from pathlib import Path
from config import validate_live_credentials

FIXTURE_PATH = Path(__file__).parent / "fixtures" / "test_responses.json"

class ProviderError(Exception):
    pass

def normalize_result(text: str, provider: str, status: str = "success") -> dict:
    return {"provider": provider, "text": text, "status": status}

class MockProvider:
    name = "mock"
    def __init__(self):
        self.fixtures = json.loads(FIXTURE_PATH.read_text(encoding="utf-8"))
    def send(self, prompt: str) -> dict:
        if prompt == "__fixture_empty__":
            return normalize_result("", self.name, "empty")
        if prompt == "__fixture_error__":
            raise ProviderError("Simulated provider failure (fixture).")
        return normalize_result(f"Mock reply: {prompt}", self.name)

class OpenAIProvider:
    name = "openai"
    def __init__(self, settings):
        # Validate locally before importing SDK or attempting a network request.
        self.api_key = validate_live_credentials("openai", settings)
        self.model = settings.openai_model
    def send(self, prompt: str) -> dict:
        try:
            from openai import OpenAI
        except ImportError as exc:
            raise RuntimeError("Install dependencies with: pip install -r requirements.txt") from exc
        client = OpenAI(api_key=self.api_key)
        response = client.responses.create(model=self.model, input=prompt)
        return normalize_result(response.output_text or "", self.name)

class GeminiProvider:
    name = "gemini"
    def __init__(self, settings):
        self.api_key = validate_live_credentials("gemini", settings)
        self.model = settings.gemini_model
    def send(self, prompt: str) -> dict:
        try:
            from google import genai
        except ImportError as exc:
            raise RuntimeError("Install dependencies with: pip install -r requirements.txt") from exc
        client = genai.Client(api_key=self.api_key)
        response = client.models.generate_content(model=self.model, contents=prompt)
        return normalize_result(response.text or "", self.name)

def create_provider(name: str, mode: str, settings):
    """Reject unknown provider names; never silently fall back."""
    normalized = name.strip().lower()
    if mode == "mock":
        if normalized in {"mock", "openai", "gemini"}:
            # Provider selector is still validated, while mock mode avoids external calls.
            return MockProvider()
    elif mode == "live":
        if normalized == "openai":
            return OpenAIProvider(settings)
        if normalized == "gemini":
            return GeminiProvider(settings)
    raise ValueError(f"Unknown or unavailable provider '{name}' for mode '{mode}'.")
