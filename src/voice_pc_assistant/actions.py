from __future__ import annotations

import subprocess
from datetime import datetime
from pathlib import Path

from .config import SETTINGS


def log_action(text: str) -> None:
    line = f"{datetime.now().isoformat()} | {text}\n"
    SETTINGS.log_file.write_text(
        SETTINGS.log_file.read_text(encoding="utf-8") + line if SETTINGS.log_file.exists() else line,
        encoding="utf-8",
    )


def open_notepad() -> str:
    subprocess.Popen(["notepad.exe"])
    return "Открыл блокнот"


def open_browser() -> str:
    subprocess.Popen(["cmd", "/c", "start", "https://www.google.com"], shell=True)
    return "Открыл браузер"


def take_screenshot() -> str:
    try:
        import pyautogui
    except Exception as exc:  # noqa: BLE001
        return f"Скриншот недоступен: {exc}"

    output = Path("screenshot.png")
    image = pyautogui.screenshot()
    image.save(output)
    return f"Скриншот сохранён: {output}"


def set_volume(percent: int) -> str:
    clamped = max(0, min(percent, 100))
    # Для MVP заглушка; обычно тут nircmd/pycaw.
    return f"Громкость установлена на {clamped}% (MVP-заглушка)"


def shutdown_pc() -> str:
    subprocess.Popen(["shutdown", "/s", "/t", "20"])
    return "Запланировано выключение через 20 секунд"
