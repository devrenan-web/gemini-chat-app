class ChatService:
    def __init__(self, client):
        self._client = client

    def send_prompt(self, prompt: str) -> str:
        """Valida o prompt, envia ao client e devolve apenas o texto da resposta."""
        if not prompt or not prompt.strip():
            raise ValueError("O prompt não pode ser vazio.")

        raw_response = self._client.generate(prompt)
        return self._extract_text(raw_response)

    @staticmethod
    def _extract_text(raw_response) -> str:
        """Extrai o texto puro do objeto de resposta devolvido pela API."""
        text = getattr(raw_response, "text", None)
        if not text:
            raise ValueError("A resposta da API não contém texto.")
        return text
