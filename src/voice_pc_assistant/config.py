from dataclasses import dataclass, field
from pathlib import Path


@dataclass(slots=True)
class Settings:
    wake_word: str = "ассистент"
    log_file: Path = Path("assistant.log")
    dangerous_keywords: tuple[str, ...] = (
        "выключи",
        "удали",
        "форматируй",
        "перезагрузи",
    )
    allowed_commands: tuple[str, ...] = (
        "открой блокнот",
        "открой браузер",
        "сделай скриншот",
        "громкость",
        "выключи компьютер",
        "стоп",
    )
    stop_phrases: set[str] = field(default_factory=lambda: {"стоп", "остановись"})


SETTINGS = Settings()
