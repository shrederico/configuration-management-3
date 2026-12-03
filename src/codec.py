"""Кодирование и декодирование машинных инструкций."""

from src.isa import OPCODE_WIDTH, OPERATIONS, Instruction

BY_OPCODE = {item.opcode: item for item in OPERATIONS.values()}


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


def decode_instruction(code: bytes, offset: int) -> Instruction:
    """Читает одну команду по байтовому смещению и разбирает её поля."""
    opcode = code[offset] & bit_mask(OPCODE_WIDTH)
    operation = BY_OPCODE.get(opcode)
    if operation is None:
        raise ValueError(f"байт {offset}: неизвестный код операции {opcode}")

    end = offset + operation.size
    if end > len(code):
        raise ValueError(f"байт {offset}: команда обрывается")
    word = int.from_bytes(code[offset:end], byteorder="little") >> OPCODE_WIDTH

    operands = []
    for width in operation.widths:
        operands.append(word & bit_mask(width))
        word >>= width
    if word:
        raise ValueError(f"байт {offset}: ненулевые неиспользуемые биты")
    return Instruction(operation, tuple(operands))


def bit_mask(width: int) -> int:
    """Маска, в которой установлены младшие width битов."""
    return (1 << width) - 1
