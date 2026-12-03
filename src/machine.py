"""Интерпретатор, регистры и память данных учебной УВМ."""

from src.codec import decode_instruction
from src.isa import OPERATIONS

REGISTER_COUNT = 8
FIRST_ADDRESS = 0


class Machine:
    """Выполняет байт-код с отдельной памятью данных."""

    def __init__(self) -> None:
        """Создаёт восемь регистров и изначально нулевую память."""
        self.registers = [0] * REGISTER_COUNT
        self.memory: dict[int, int] = {}

    def run(self, code: bytes) -> None:
        """Последовательно декодирует и исполняет команды до конца файла."""
        handlers = {
            OPERATIONS["load_const"]: self.load_const,
            OPERATIONS["load"]: self.load,
            OPERATIONS["store"]: self.store,
            OPERATIONS["ne"]: self.not_equal,
        }
        offset = 0
        while offset < len(code):
            instruction = decode_instruction(code, offset)
            handler = handlers[instruction.operation]
            handler(*instruction.operands)
            offset += instruction.operation.size

    def load_const(self, value: int, destination: int) -> None:
        """Записывает константу в регистр."""
        self.registers[destination] = value

    def load(self, destination: int, offset: int, base: int) -> None:
        """Читает ячейку по сумме регистра-адреса и смещения."""
        address = self.registers[base] + offset
        self.registers[destination] = self.read_memory(address)

    def store(self, source: int, base: int) -> None:
        """Сохраняет значение регистра по адресу из другого регистра."""
        self.memory[self.registers[base]] = self.registers[source]

    def not_equal(self, base: int, source: int) -> None:
        """Сравнивает ячейку с регистром и пишет 0 или 1 в ту же ячейку."""
        address = self.registers[base]
        value = self.read_memory(address)
        self.memory[address] = int(value != self.registers[source])

    def read_memory(self, address: int) -> int:
        """Возвращает значение ячейки, для пустой ячейки — ноль."""
        return self.memory.get(address, 0)

    def dump(self, start: int, end: int) -> dict[int, int]:
        """Возвращает ячейки от start до end включительно."""
        if not FIRST_ADDRESS <= start <= end:
            raise ValueError("диапазон должен удовлетворять 0 <= START <= END")
        return {
            address: self.read_memory(address)
            for address in range(start, end + 1)
        }
