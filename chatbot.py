import config
from providers import ask_ollama

def model_name():
    if config.PROVIDER == "OLLAMA":
        return config.OLLAMA_MODEL

def check_setup():
    if config.PROVIDER != "OLLAMA":
        return ("LLM PROVIDER is " + config.PROVIDER + ".\n"
        "Please send LLM_PROVIDER to OLLAMA in the .env file."
)
    if not model_name():
        return ("The model name for " + config.PROVIDER + " is missing.\n"
                "Please set " + config.PROVIDER.upper() + "Model in the .env file.")

def ask_llm(message):
    if config.PROVIDER == "OLLAMA":
        return ask_ollama(message)


def main():
    Problem = check_setup()
    if Problem:
        print("Error:", Problem)
        return

    print("=" * 40)
    print("      Simple OLLAMA CLI chatbot")
    print("=" * 40)
    print("\nProvider :", config.PROVIDER)
    print("Model :", model_name())

    while True:
        message = input("\nYou :").strip()

        if message in ("stop", "exit"):
            print("GoodBye!!")
            break

        if not message:
            continue

        try:
            print(f"\nAssistant: {ask_llm(message)}")
        except Exception as e:
            print(f"Sorry, The request failed: {e}")


if __name__ == "__main__":
    main()