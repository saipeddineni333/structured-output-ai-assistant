"""Conversation history is isolated per object and bounded to five turns."""
from collections import deque
from dataclasses import dataclass, field

@dataclass
class Conversation:
    max_turns: int = 5
    messages: deque = field(default_factory=deque)

    def __post_init__(self):
        if self.max_turns < 1:
            raise ValueError("max_turns must be at least 1")
        self.messages = deque(self.messages, maxlen=self.max_turns * 2)

    def add_turn(self, user_text: str, assistant_text: str) -> None:
        self.messages.append({"role": "user", "content": user_text})
        self.messages.append({"role": "assistant", "content": assistant_text})

    def get_messages(self) -> list[dict]:
        return list(self.messages)
