from types import SimpleNamespace
from unittest.mock import MagicMock, patch

from streamlit.testing.v1 import AppTest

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


@patch("groq.Groq")
def test_streamlit_chat_flow_and_clear(mock_groq):
    mock_client = MagicMock()
    mock_client.chat.completions.create.return_value = SimpleNamespace(
        choices=[SimpleNamespace(message=SimpleNamespace(content="Hello from Groq!"))]
    )
    mock_groq.return_value = mock_client

    at = AppTest.from_file("app.py").run(timeout=15)
    assert not at.exception

    at.sidebar.text_input[0].input("test-key").run(timeout=15)
    at.chat_input[0].set_value("Hi there").run(timeout=15)
    assert not at.exception
    assert any("Hello from Groq!" in m.value for m in at.markdown)

    clear_btn = next(b for b in at.sidebar.button if "Clear Chat" in b.label)
    clear_btn.click().run(timeout=15)
    assert not at.exception
    assert not any("Hello from Groq!" in m.value for m in at.markdown)
