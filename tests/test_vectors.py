"""Сквозная проверка итоговой задачи на трёх векторах."""

from unittest import TestCase

from tests.test_machine import run_example

INPUT_ADDRESSES = range(8)
OUTPUT_ADDRESSES = range(16, 24)


class VectorTests(TestCase):
    """Сравнивает рассчитанные векторы с эталоном."""

    def test_vector_programs(self):
        """Исходные данные сохраняются, выход совпадает для всех примеров."""
        cases = (
            (
                "vector_mixed",
                [59, 7, 59, 60, 0, 59, 42, 58],
                [0, 1, 0, 1, 1, 0, 1, 1],
            ),
            ("vector_equal", [59] * 8, [0] * 8),
            (
                "vector_different",
                [0, 1, 2, 58, 60, 255, 1024, 16777215],
                [1] * 8,
            ),
        )
        for name, source, expected in cases:
            with self.subTest(example=name):
                dump = run_example(name, 0, 23)
                original = [dump[str(addr)] for addr in INPUT_ADDRESSES]
                result = [dump[str(addr)] for addr in OUTPUT_ADDRESSES]
                self.assertEqual(original, source)
                self.assertEqual(result, expected)
                self.assertTrue(all(type(value) is int for value in result))
