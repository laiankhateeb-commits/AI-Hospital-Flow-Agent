
from src.state import StateManager


def test_conversations_have_separate_states():
    manager = StateManager()

    conversation_a = manager.get_state("conversation_A")
    conversation_b = manager.get_state("conversation_B")

    conversation_a.decision = {
        "patient_id": "P1",
        "target_doctor": "D2"
    }

    assert conversation_b.decision is None


def test_same_conversation_keeps_its_state():
    manager = StateManager()

    first = manager.get_state("conversation_A")
    first.human_approval = True

    second = manager.get_state("conversation_A")

    assert second.human_approval is True


def test_different_conversations_have_different_ids():
    manager = StateManager()

    state_a = manager.get_state("conversation_A")
    state_b = manager.get_state("conversation_B")

    assert state_a.conversation_id != state_b.conversation_id
