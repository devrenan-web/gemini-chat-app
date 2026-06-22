import os
from google import genai


class GeminiClient:
    """Wrapper fino sobre o SDK oficial do Gemini (google-genai)."""

    def __init__(self, api_key: str | None = None, model: str = "gemini-2.5-flash"):
        api_key = api_key or os.environ.get("GEMINI_API_KEY")
        if not api_key:
            raise ValueError(
                "GEMINI_API_KEY não foi definida. "
                "Exporte a variável de ambiente ou crie um arquivo .env "
                "(veja .env.example)."
            )
        self._client = genai.Client(api_key=api_key)
        self._model = model

    def generate(self, prompt: str):
        """Envia o prompt para o Gemini e devolve o objeto de resposta bruto do SDK."""
        return self._client.models.generate_content(
            model=self._model,
            contents=prompt,
        )
