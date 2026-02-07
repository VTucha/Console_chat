from .assistant import process_input


def console_confirm(prompt: str) -> bool:
    answer = input(prompt).strip().lower()
    return answer in {"да", "yes", "y"}


def main() -> None:
    print("Voice PC Assistant (MVP). Введите команды в формате: 'ассистент ...'")
    while True:
        text = input("> ")
        result = process_input(text, ask_confirmation=console_confirm)
        print(result.response)
        if result.should_stop:
            break


if __name__ == "__main__":
    main()
