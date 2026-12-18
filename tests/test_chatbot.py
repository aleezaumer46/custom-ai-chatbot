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
    history = [
        {"role": "user", "content": ""},
        {"role": "invalid", "content": "Ignored"},
        {"role": "user", "content": "Test"},
    ]
    msgs = build_chat_messages(history, "")
    assert msgs == [{"role": "user", "content": "Test"}]


def test_streamlit_chat_renders_and_handles_missing_key(monkeypatch):
    monkeypatch.setattr("dotenv.load_dotenv", lambda *args, **kwargs: False)
    monkeypatch.delenv("GROQ_API_KEY", raising=False)

    at = AppTest.from_file("app.py").run(timeout=15)
    assert not at.exception

    at.chat_input[0].set_value("Hello").run(timeout=15)
    assert not at.exception
    assert any("Groq API Key not found" in m.value for m in at.markdown)

    clear_btn = next(b for b in at.sidebar.button if "Clear Chat" in b.label)
    clear_btn.click().run(timeout=15)
    assert not at.exception
    assert not any("Groq API Key not found" in m.value for m in at.markdown)
