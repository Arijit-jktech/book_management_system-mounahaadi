import subprocess


class LlamaClient:
    """A small wrapper that prefers a local `ollama` CLI if available,
    otherwise falls back to a simple deterministic summarizer.
    """

    def __init__(self, model_name: str = "llama3"):
        self.model_name = model_name

    def generate_summary(self, text: str, max_tokens: int = 200) -> str:
        try:
            proc = subprocess.run([
                "ollama",
                "generate",
                self.model_name,
                text,
                "--max-tokens",
                str(max_tokens),
            ], capture_output=True, text=True, timeout=10)
            if proc.returncode == 0 and proc.stdout:
                return proc.stdout.strip()
        except Exception:
            pass

        # Fallback summarizer
        sentences = text.replace("\n", " ").split('.')
        if len(sentences) >= 3:
            return '.'.join(sentences[:3]).strip() + '.'
        return text[:400].strip()
