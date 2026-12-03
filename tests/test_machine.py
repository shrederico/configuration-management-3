"""Проверки интерпретатора и запуска обеих команд CLI."""

import json
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase

from src.machine import Machine
from tests.test_assembler import EXAMPLES

RUN = EXAMPLES.parent / "run.sh"


def run_example(name: str, start: int, end: int) -> dict[str, int]:
    """Ассемблирует программу и читает её дамп из временного каталога."""
    with TemporaryDirectory() as temporary:
        folder = Path(temporary)
        binary = folder / "program.bin"
        dump = folder / "dump.json"
        subprocess.run(
            [RUN, "assemble", EXAMPLES / f"{name}.csv", binary],
            check=True, capture_output=True,
        )
        subprocess.run(
            [RUN, "run", binary, dump, str(start), str(end)],
            check=True, capture_output=True,
        )
        return json.loads(dump.read_text(encoding="utf-8"))


class MachineTests(TestCase):
    """Проверяет разбор машинного кода и операции с памятью."""

    def test_copy(self):
        """Копия совпадает с исходным массивом по другому адресу."""
        dump = run_example("copy", 0, 18)
        expected = [13, 42, 7]
        self.assertEqual([dump[str(addr)] for addr in range(3)], expected)
        self.assertEqual([dump[str(addr)] for addr in range(16, 19)], expected)

    def test_empty_program(self):
        """Машина принимает пустую программу и выдаёт нулевые ячейки."""
        machine = Machine()
        machine.run(b"")
        self.assertEqual(machine.dump(4, 4), {4: 0})

    def test_invalid_dump_range(self):
        """Отрицательные и обратные диапазоны приводят к ошибке."""
        machine = Machine()
        for start, end in ((-1, 3), (4, 3)):
            with self.subTest(start=start, end=end):
                with self.assertRaisesRegex(ValueError, "диапазон"):
                    machine.dump(start, end)

    def test_bad_binary(self):
        """Повреждённый код выдаёт ошибку с байтовой позицией."""
        cases = (
            ("00", "неизвестный код операции"),
            ("0A 00 00", "команда обрывается"),
            ("07 08", "ненулевые неиспользуемые биты"),
        )
        for data, message in cases:
            with self.subTest(data=data):
                with self.assertRaisesRegex(ValueError, f"байт 0: {message}"):
                    Machine().run(bytes.fromhex(data))

    def test_not_equal(self):
        """Равная ячейка становится нулём, отличающаяся — единицей."""
        dump = run_example("compare", 24, 25)
        self.assertEqual(dump, {"24": 0, "25": 1})
