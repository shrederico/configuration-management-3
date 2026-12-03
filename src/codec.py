"""Кодирование инструкций в машинные байты."""

from src.isa import OPCODE_WIDTH, Instruction


def encode_instruction(instruction: Instruction) -> bytes:
    """Упаковывает поля команды, начиная с младших битов."""
    operation = instruction.operation
    word = operation.opcode
    shift = OPCODE_WIDTH
    for operand, width in zip(instruction.operands, operation.widths):
        word |= operand << shift
        shift += width
    return word.to_bytes(operation.size, byteorder="little")


def format_bytes(data: bytes) -> str:
    """Возвращает шестнадцатеричные байты в формате методички."""
    return ", ".join(f"0x{byte:02X}" for byte in data)
