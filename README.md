# Chat com Gemini

Aplicação simples de linha de comando que envia um prompt para a API do
Google Gemini e exibe a resposta. Projeto desenvolvido para a Atividade
Integradora de Software Craftsmanship.

## Estrutura do projeto

```
gemini-chat-app/
├── gemini_client.py        # Única responsabilidade: falar com a API do Gemini
├── chat_service.py         # Regra de negócio: enviar prompt e extrair resposta
├── cli.py                  # Interface de linha de comando (ponto de entrada)
├── tests/
│   └── test_chat_service.py  # Testes de ENVIO e de RECEBIMENTO
├── .github/workflows/tests.yml  # Pipeline de CI (GitHub Actions)
├── requirements.txt
├── .env.example
└── .gitignore
```

## Como rodar localmente

1. Crie e ative um ambiente virtual:
   ```bash
   python -m venv venv
   source venv/bin/activate
   ```

2. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```

3. Pegue uma chave de API gratuita em https://aistudio.google.com/apikey

4. Copie `.env.example` para `.env` e cole sua chave:
   ```bash
   cp .env.example .env
   # edite o .env e coloque sua chave de verdade
   ```

5. Execute:
   ```bash
   python cli.py
   ```

## Como rodar os testes

```bash
pytest -v
```

Os testes **não precisam de chave de API nem de internet** — eles usam um
"dublê" (mock) no lugar da API real, isolando a lógica que queremos testar.

## Boas práticas aplicadas

- **Single Responsibility Principle (SRP)**: `GeminiClient` só fala com a
  API; `ChatService` só orquestra a lógica; `cli.py` só cuida da
  entrada/saída de texto.
- **Dependency Inversion Principle (DIP)**: `ChatService` depende de
  qualquer objeto com um método `.generate()`, não da classe concreta do
  Google. Isso é o que permite testar sem chamar a API real.
- **Nomes significativos**: funções e variáveis descrevem exatamente o
  que fazem (`send_prompt`, `_extract_text`, `fake_client`).
- **Tratamento de erros explícito**: prompt vazio ou resposta sem texto
  geram `ValueError` com mensagem clara, em vez de falhar silenciosamente.
- **Configuração fora do código**: a chave de API vem de variável de
  ambiente, nunca fica hardcoded no código-fonte.
