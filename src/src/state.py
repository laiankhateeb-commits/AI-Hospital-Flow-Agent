from dataclasses import dataclass, field
from typing import Optional


@dataclass
class ConversationState:
    conversation_id: str
    clinic_snapshot: dict = field(default_factory=dict)
    alternatives: list = field(default_factory=list)
    decision: Optional[dict] = None
    human_approval: bool = False
    execution_result: Optional[dict] = None


class StateManager:
    def __init__(self):
        self.conversations = {}

    def get_state(self, conversation_id: str) -> ConversationState:
        if conversation_id not in self.conversations:
            self.conversations[conversation_id] = ConversationState(
                conversation_id=conversation_id
            )

        return self.conversations[conversation_id]
