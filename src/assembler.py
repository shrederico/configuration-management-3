"""Разбор CSV-программ учебной УВМ."""

import csv
from typing import TextIO

from src.isa import OPERATIONS, Instruction


def parse_instruction(row: list[str]) -> Instruction:
    """Разбирает и проверяет поля одной строки CSV."""
    mnemonic, *fields = row
    operation = OPERATIONS.get(mnemonic)
    if operation is None:
        raise ValueError(f"неизвестная команда {mnemonic!r}")
    if len(fields) != len(operation.widths):
        raise ValueError(
            f"команда {mnemonic} ожидает операндов: {len(operation.widths)}"
        )

    operands = tuple(int(field, 10) for field in fields)
    for name, operand, width in zip("BCD", operands, operation.widths):
        field_range = range(1 << width)
        if operand not in field_range:
            raise ValueError(f"поле {name} вне диапазона {field_range}")
    return Instruction(operation, operands)


def parse_program(source: TextIO) -> list[Instruction]:
    """Возвращает список команд с проверкой CSV и номерами строк в ошибках."""
    reader = csv.reader(source, strict=True)
    program = []
    try:
        for row in reader:
            fields = [field.strip() for field in row]
            if fields and fields != [""]:
                program.append(parse_instruction(fields))
    except (ValueError, csv.Error) as error:
        raise ValueError(f"строка {reader.line_num}: {error}") from error
    return program
