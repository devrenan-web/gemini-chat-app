"""
test_chat_service.py

Dois testes obrigatórios pedidos pela atividade:

1. test_envio_chama_client_com_o_prompt_correto
   -> Valida a unidade lógica de ENVIO: garante que o ChatService manda
      para o client exatamente o prompt que o usuário digitou.

2. test_recebimento_extrai_texto_da_resposta
   -> Valida a unidade lógica de RECEBIMENTO: garante que o texto vindo
      da API é corretamente extraído e devolvido pelo serviço.

Os dois usam um client "fake" (unittest.mock.Mock) no lugar do
GeminiClient real. Isso é o que torna os testes:
  - isolados (não dependem da API do Google estar de pé)
  - consistentes (sempre dão o mesmo resultado, sem variar por causa da IA)
  - rápidos e gratuitos (não fazem chamada de rede nem gastam cota)
  - executáveis no GitHub Actions sem precisar configurar chave de API
"""

from unittest.mock import Mock
import pytest

from chat_service import ChatService


def test_envio_chama_client_com_o_prompt_correto():
    """ENVIO: o prompt do usuário deve chegar intacto até o client."""
    fake_client = Mock()
    fake_client.generate.return_value = Mock(text="qualquer resposta")
    service = ChatService(fake_client)

    service.send_prompt("Qual a capital do Brasil?")

    fake_client.generate.assert_called_once_with("Qual a capital do Brasil?")


def test_recebimento_extrai_texto_da_resposta():
    """RECEBIMENTO: o texto da resposta da API deve ser extraído corretamente."""
    fake_client = Mock()
    fake_client.generate.return_value = Mock(text="Brasília é a capital do Brasil.")
    service = ChatService(fake_client)

    resultado = service.send_prompt("Qual a capital do Brasil?")

    assert resultado == "Brasília é a capital do Brasil."


def test_prompt_vazio_lanca_erro():
    """Teste extra (bônus): valida o tratamento de erro para entrada inválida."""
    fake_client = Mock()
    service = ChatService(fake_client)

    with pytest.raises(ValueError):
        service.send_prompt("   ")
