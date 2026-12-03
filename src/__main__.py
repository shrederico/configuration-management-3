"""Командная строка ассемблера УВМ."""

import argparse
from pathlib import Path

from src.assembler import parse_program
from src.codec import encode_instruction, format_bytes


def main() -> None:
    """Ассемблирует программу и сохраняет двоичный файл."""
    parser = argparse.ArgumentParser(description="Учебная УВМ, вариант 10")
    commands = parser.add_subparsers(dest="command", required=True)
    assemble = commands.add_parser("assemble", help="ассемблировать CSV")
    assemble.add_argument("source", type=Path, help="исходная CSV-программа")
    assemble.add_argument("output", type=Path, help="выходной бинарный файл")
    assemble.add_argument("--test", action="store_true", help="режим теста")
    args = parser.parse_args()

    try:
        with args.source.open(encoding="utf-8-sig", newline="") as source:
            program = parse_program(source)
        encoded = [encode_instruction(item) for item in program]
        args.output.write_bytes(b"".join(encoded))
    except (ValueError, OSError) as error:
        parser.error(str(error))
    print(f"Ассемблировано команд: {len(program)}")
    if args.test:
        for instruction in encoded:
            print(format_bytes(instruction))


if __name__ == "__main__":
    main()
