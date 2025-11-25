from app.services.llama_client import LlamaClient


def test_llama_fallback():
    client = LlamaClient()
    text = "This is a test. It should summarize into a short paragraph. More sentences follow. End."
    s = client.generate_summary(text)
    assert isinstance(s, str)
    assert len(s) > 0
