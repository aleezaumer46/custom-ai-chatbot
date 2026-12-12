from app import build_chat_messages


def test_build_chat_messages_includes_system_and_history():
    history = [
        {"role": "user", "content": "Hi"},
        {"role": "assistant", "content": "Hello!"},
    ]
    msgs = build_chat_messages(history, "Be concise.")
    assert msgs == [
        {"role": "system", "content": "Be concise."},
        {"role": "user", "content": "Hi"},
        {"role": "assistant", "content": "Hello!"},
    ]


def test_build_chat_messages_skips_empty_entries():
    history = [{"role": "user", "content": ""}, {"role": "user", "content": "Test"}]
    msgs = build_chat_messages(history, "")
    assert msgs == [{"role": "user", "content": "Test"}]
