"""Спецификация команд УВМ для Варианта №18."""

from dataclasses import dataclass
from typing import Dict, List

OP_LOAD = 16
OP_READ = 78
OP_WRITE = 163
OP_OR = 19

SIZE_LOAD = 6
SIZE_READ = 5
SIZE_WRITE = 3
SIZE_OR = 5

OPCODE_SIZE_MAP: Dict[int, int] = {
    OP_LOAD: SIZE_LOAD,
    OP_READ: SIZE_READ,
    OP_WRITE: SIZE_WRITE,
    OP_OR: SIZE_OR,
}

MNEMONIC_TO_OP: Dict[str, int] = {
    'LOAD': OP_LOAD,
    'READ': OP_READ,
    'WRITE': OP_WRITE,
    'OR': OP_OR,
}


@dataclass
class Instruction:
    """Промежуточное представление инструкции УВМ."""

    a: int
    b: int
    c: int
    d: int = 0

    def format_fields(self) -> str:
        """Форматирует поля команды для режима тестирования."""
        if self.a == OP_READ:
            return f'A={self.a}, B={self.b}, C={self.c}, D={self.d}'
        return f'A={self.a}, B={self.b}, C={self.c}'


def encode_instruction(inst: Instruction) -> bytes:
    """Кодирует инструкцию в машинный код (little-endian)."""
    if inst.a == OP_LOAD:
        val = inst.a | (inst.b << 8) | (inst.c << 13)
        return val.to_bytes(SIZE_LOAD, 'little')
    if inst.a == OP_READ:
        val = inst.a | (inst.b << 8) | (inst.c << 13) | (inst.d << 18)
        return val.to_bytes(SIZE_READ, 'little')
    if inst.a == OP_WRITE:
        val = inst.a | (inst.b << 8) | (inst.c << 13)
        return val.to_bytes(SIZE_WRITE, 'little')
    if inst.a == OP_OR:
        val = inst.a | (inst.b << 8) | (inst.c << 13)
        return val.to_bytes(SIZE_OR, 'little')
    raise ValueError(f'Неизвестный код операции: {inst.a}')


def decode_instruction(data: bytes) -> Instruction:
    """Декодирует первую инструкцию из среза байтов."""
    opcode = data[0]
    size = OPCODE_SIZE_MAP.get(opcode)
    if size is None:
        raise ValueError(f'Неизвестный опкод в бинарнике: {opcode}')
    val = int.from_bytes(data[:size], 'little')
    b = (val >> 8) & 0x1F
    if opcode == OP_LOAD:
        c = (val >> 13) & 0xFFFFFFFF
        return Instruction(a=opcode, b=b, c=c)
    if opcode == OP_READ:
        c = (val >> 13) & 0x1F
        d = (val >> 18) & 0x7FFF
        return Instruction(a=opcode, b=b, c=c, d=d)
    if opcode == OP_WRITE:
        c = (val >> 13) & 0x1F
        return Instruction(a=opcode, b=b, c=c)
    c = (val >> 13) & 0x7FFFFF
    return Instruction(a=opcode, b=b, c=c)


def format_bytes(raw: bytes) -> str:
    """Возвращает строку байтов в формате 0x10, 0x8D, ..."""
    return ', '.join(f'0x{byte:02X}' for byte in raw)
