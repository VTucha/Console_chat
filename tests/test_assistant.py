import tempfile
import unittest
from pathlib import Path

from src.voice_pc_assistant.assistant import process_input
from src.voice_pc_assistant.config import SETTINGS


class AssistantTests(unittest.TestCase):
    def setUp(self):
        self.tmpdir = tempfile.TemporaryDirectory()
        self._old_log = SETTINGS.log_file
        SETTINGS.log_file = Path(self.tmpdir.name) / "assistant.log"

    def tearDown(self):
        SETTINGS.log_file = self._old_log
        self.tmpdir.cleanup()

    def test_requires_wake_word(self):
        result = process_input("открой блокнот")
        self.assertIn("Жду wake-word", result.response)

    def test_stop_phrase(self):
        result = process_input("ассистент стоп")
        self.assertTrue(result.should_stop)

    def test_dangerous_command_needs_confirmation(self):
        result = process_input("ассистент выключи компьютер", ask_confirmation=lambda _: False)
        self.assertEqual("Опасная команда отменена", result.response)


if __name__ == "__main__":
    unittest.main()
