"""Командная строка ассемблера и интерпретатора УВМ."""

import argparse
import json
from pathlib import Path

from src.assembler import parse_program
from src.codec import encode_instruction, format_bytes
from src.machine import Machine


def assemble(args: argparse.Namespace) -> None:
    """Ассемблирует программу и сохраняет двоичный файл."""
    with args.source.open(encoding="utf-8-sig", newline="") as source:
        program = parse_program(source)
    encoded = [encode_instruction(item) for item in program]
    args.output.write_bytes(b"".join(encoded))

    print(f"Ассемблировано команд: {len(program)}")
    if args.test:
        for instruction in encoded:
            print(format_bytes(instruction))


def interpret(args: argparse.Namespace) -> None:
    """Исполняет байт-код и сохраняет диапазон памяти в JSON."""
    machine = Machine()
    machine.run(args.binary.read_bytes())
    dump = machine.dump(args.start, args.end)
    args.output.write_text(json.dumps(dump, indent=2) + "\n", encoding="utf-8")


def main() -> None:
    """Разбирает аргументы и запускает выбранную команду."""
    parser = argparse.ArgumentParser(description="Учебная УВМ, вариант 10")
    commands = parser.add_subparsers(dest="command", required=True)

    assembly = commands.add_parser("assemble", help="ассемблировать CSV")
    assembly.add_argument("source", type=Path, help="исходная CSV-программа")
    assembly.add_argument("output", type=Path, help="выходной бинарный файл")
    assembly.add_argument("--test", action="store_true", help="режим теста")
    assembly.set_defaults(handler=assemble)

    execution = commands.add_parser("run", help="выполнить машинный код")
    execution.add_argument("binary", type=Path, help="двоичный файл программы")
    execution.add_argument("output", type=Path, help="выходной файл дампа JSON")
    execution.add_argument("start", type=int, metavar="START")
    execution.add_argument("end", type=int, metavar="END")
    execution.set_defaults(handler=interpret)

    args = parser.parse_args()
    try:
        args.handler(args)
    except (ValueError, OSError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
