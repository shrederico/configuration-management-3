"""Формат команд УВМ и их промежуточное представление."""

from dataclasses import dataclass

OPCODE_WIDTH = 5


@dataclass(frozen=True)
class Operation:
    """Код операции, размер команды в байтах и ширины полей B–D."""

    opcode: int
    size: int
    widths: tuple[int, ...]


OPERATIONS = {
    "load_const": Operation(10, 4, (24, 3)),
    "load": Operation(9, 2, (3, 5, 3)),
    "store": Operation(7, 2, (3, 3)),
    "ne": Operation(12, 2, (3, 3)),
}


@dataclass(frozen=True)
class Instruction:
    """Операция и значения её полей в порядке B, C, D."""

    operation: Operation
    operands: tuple[int, ...]
