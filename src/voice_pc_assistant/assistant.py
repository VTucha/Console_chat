from __future__ import annotations

from dataclasses import dataclass

from . import actions
from .config import SETTINGS


@dataclass(slots=True)
class AssistantResult:
    response: str
    should_stop: bool = False


def _is_dangerous(command: str) -> bool:
    lowered = command.lower()
    return any(keyword in lowered for keyword in SETTINGS.dangerous_keywords)


def _check_wake_word(text: str) -> str | None:
    lowered = text.strip().lower()
    prefix = f"{SETTINGS.wake_word} "
    if not lowered.startswith(prefix):
        return None
    return lowered[len(prefix) :].strip()


def process_input(text: str, ask_confirmation: callable | None = None) -> AssistantResult:
    command = _check_wake_word(text)
    if not command:
        return AssistantResult("Жду wake-word: 'ассистент ...'")

    if command in SETTINGS.stop_phrases or command == "стоп":
        actions.log_action("STOP")
        return AssistantResult("Останавливаюсь", should_stop=True)

    if _is_dangerous(command):
        confirmer = ask_confirmation or (lambda prompt: False)
        if not confirmer(f"Подтвердить опасную команду '{command}'? [да/нет]: "):
            actions.log_action(f"DENY {command}")
            return AssistantResult("Опасная команда отменена")

    response = _dispatch(command)
    actions.log_action(f"OK {command} -> {response}")
    return AssistantResult(response)


def _dispatch(command: str) -> str:
    if command == "открой блокнот":
        return actions.open_notepad()
    if command == "открой браузер":
        return actions.open_browser()
    if command == "сделай скриншот":
        return actions.take_screenshot()
    if command.startswith("громкость"):
        parts = command.split()
        if len(parts) == 2 and parts[1].isdigit():
            return actions.set_volume(int(parts[1]))
        return "Формат: ассистент громкость <0-100>"
    if command == "выключи компьютер":
        return actions.shutdown_pc()
    return "Не понял команду"
