"""Автоматические проверки машинных байтов."""

from io import StringIO
from unittest import TestCase

from src.assembler import parse_program
from src.codec import encode_instruction, format_bytes
from tests.test_assembler import EXAMPLES


class CodecTests(TestCase):
    """Проверяет кодирование команд УВМ."""

    def test_specification_bytes(self):
        """Каждая из четырёх команд совпадает с эталоном."""
        with (EXAMPLES / "specification.csv").open() as source:
            program = parse_program(source)
        self.assertEqual(
            [encode_instruction(item) for item in program],
            [bytes.fromhex(word) for word in (
                "AA 0F 00 A0", "E9 EE", "47 00", "0C 05",
            )],
        )

    def test_highest_constant_and_offset(self):
        """Все биты максимальной константы и смещения сохраняются."""
        program = parse_program(StringIO(
            "load_const,16777215,7\nload,7,31,7\n"
        ))
        self.assertEqual(
            [format_bytes(encode_instruction(item)) for item in program],
            ["0xEA, 0xFF, 0xFF, 0xFF", "0xE9, 0xFF"],
        )
