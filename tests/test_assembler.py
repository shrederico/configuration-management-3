"""Автоматические проверки разбора CSV."""

from io import StringIO
from pathlib import Path
from unittest import TestCase

from src.assembler import parse_program
from src.isa import OPERATIONS

EXAMPLES = Path(__file__).resolve().parents[1] / "examples"


class AssemblerTests(TestCase):
    """Проверяет промежуточное представление и диагностику."""

    def test_specification_fields(self):
        """Четыре строки из методички дают точные значения полей."""
        with (EXAMPLES / "specification.csv").open() as source:
            program = parse_program(source)
        self.assertEqual([
            (item.operation.opcode, *item.operands) for item in program
        ], [
            (10, 125, 5),
            (9, 7, 14, 7),
            (7, 2, 0),
            (12, 0, 5),
        ])

    def test_trimmed_fields_and_blank_rows(self):
        """Парсер поддерживает пробелы и пустые строки."""
        program = parse_program(StringIO("\n load_const , 0 , 7 \n"))
        instruction, = program
        self.assertEqual(instruction.operation, OPERATIONS["load_const"])
        self.assertEqual(instruction.operands, (0, 7))

    def test_invalid_input(self):
        """Ошибки указывают номер строки исходного файла."""
        sources = (
            "unknown,1,2",
            "store,1",
            "store,1,2,3",
            "load,1,-1,2",
            "load,1,32,2",
            "store,8,0",
            "load_const,16777216,0",
            "load_const,abc,0",
            'store,"1,0',
        )
        for source in sources:
            with self.subTest(source=source):
                with self.assertRaisesRegex(ValueError, "строка 2"):
                    parse_program(StringIO(f"\n{source}\n"))
