import asyncio
import unittest
from config import Settings, validate_live_credentials
from conversation import Conversation
from errors import classify_provider_error
from main import validate_prompt, estimate_cost
from providers import create_provider, ProviderError
from streaming import collect_stream
from tools_dispatcher import dispatch_tool

SETTINGS = Settings("mock", None, None, "gpt-5.4-mini", "gemini-2.5-flash")

class ProjectTests(unittest.TestCase):
    def test_unknown_provider_rejected(self):
        with self.assertRaises(ValueError):
            create_provider("not-a-provider", "mock", SETTINGS)

    def test_blank_and_oversized_prompts_rejected(self):
        with self.assertRaises(ValueError):
            validate_prompt("   ")
        with self.assertRaises(ValueError):
            validate_prompt("x" * 2001)

    def test_valid_prompt(self):
        self.assertEqual(validate_prompt("  hello  "), "hello")

    def test_conversations_isolated_and_capped(self):
        first, second = Conversation(), Conversation()
        first.add_turn("A", "reply A")
        second.add_turn("B", "reply B")
        for i in range(7):
            first.add_turn(f"question {i}", f"answer {i}")
        self.assertEqual(len(first.get_messages()), 10)
        self.assertEqual(second.get_messages()[0]["content"], "B")
        self.assertNotIn("A", [m["content"] for m in second.get_messages()])

    def test_mock_valid_empty_and_exception_fixtures(self):
        provider = create_provider("mock", "mock", SETTINGS)
        self.assertEqual(provider.send("independent test")["status"], "success")
        self.assertEqual(provider.send("__fixture_empty__")["status"], "empty")
        with self.assertRaises(ProviderError):
            provider.send("__fixture_error__")

    def test_missing_key_fails_locally(self):
        with self.assertRaisesRegex(RuntimeError, "No network request was made"):
            validate_live_credentials("openai", SETTINGS)

    def test_stream_three_chunks(self):
        self.assertEqual(asyncio.run(collect_stream(["A", "B", "C"])), "ABC")

    def test_interrupted_stream(self):
        with self.assertRaises(ConnectionError):
            asyncio.run(collect_stream(["A", "B", "C"], interrupt_after=2))

    def test_tool_dispatch_allowlist(self):
        self.assertIn("Sample weather", dispatch_tool("get_weather", {"city": "Pune"}))
        with self.assertRaises(ValueError):
            dispatch_tool("delete_everything", {})

    def test_error_classification(self):
        self.assertEqual(classify_provider_error(401)["category"], "authentication")
        self.assertEqual(classify_provider_error(429)["category"], "rate_limit")
        self.assertEqual(classify_provider_error(503)["category"], "temporary_unavailable")

    def test_cost_estimate_and_negative_boundary(self):
        self.assertGreater(estimate_cost(10, 5), 0)
        with self.assertRaises(ValueError):
            estimate_cost(-1, 0)

if __name__ == "__main__":
    unittest.main()
