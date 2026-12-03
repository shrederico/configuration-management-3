"""Командная строка ассемблера УВМ."""

import argparse
from pathlib import Path

from src.assembler import parse_program
from src.isa import format_fields


def main() -> None:
    """Читает программу и выводит промежуточное представление."""
    parser = argparse.ArgumentParser(description="Учебная УВМ, вариант 10")
    commands = parser.add_subparsers(dest="command", required=True)
    assemble = commands.add_parser("assemble", help="разобрать CSV-программу")
    assemble.add_argument("source", type=Path, help="исходная CSV-программа")
    assemble.add_argument("output", type=Path, help="выходной бинарный файл")
    assemble.add_argument("--test", action="store_true", help="режим теста")
    args = parser.parse_args()

    try:
        with args.source.open(encoding="utf-8-sig", newline="") as source:
            program = parse_program(source)
    except (ValueError, OSError) as error:
        parser.error(str(error))
    if args.test:
        for instruction in program:
            print(format_fields(instruction))


if __name__ == "__main__":
    main()
