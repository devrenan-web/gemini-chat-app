from dotenv import load_dotenv
from gemini_client import GeminiClient
from chat_service import ChatService


def main():
    load_dotenv()  # carrega GEMINI_API_KEY de um arquivo .env, se existir

    client = GeminiClient()
    service = ChatService(client)

    print("=== Chat com Gemini ===")
    print("Digite seu prompt e pressione Enter. Digite 'sair' para encerrar.\n")

    while True:
        prompt = input("Você: ").strip()

        if prompt.lower() in ("sair", "exit", "quit"):
            print("Até mais!")
            break

        try:
            resposta = service.send_prompt(prompt)
            print(f"\nGemini: {resposta}\n")
        except ValueError as erro:
            print(f"Erro: {erro}\n")


if __name__ == "__main__":
    main()
