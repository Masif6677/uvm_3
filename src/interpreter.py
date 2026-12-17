"""Интерпретатор УВМ (Этап 4: АЛУ с побитовым ИЛИ)."""

import argparse
from pathlib import Path
import sys
from typing import List, Optional
import xml.etree.ElementTree as ET

from src.spec import (
    Instruction,
    OPCODE_SIZE_MAP,
    OP_LOAD,
    OP_OR,
    OP_READ,
    OP_WRITE,
    decode_instruction,
)

MEMORY_SIZE = 1024
REG_COUNT = 32
EXIT_OK = 0


class UVM:
    """Учебная виртуальная машина с объединенной памятью."""

    def __init__(self) -> None:
        self.memory: List[int] = [0] * MEMORY_SIZE
        self.regs: List[int] = [0] * REG_COUNT

    def execute(self, inst: Instruction) -> None:
        """Выполняет одну инструкцию УВМ."""
        if inst.a == OP_LOAD:
            self.regs[inst.b] = inst.c
        elif inst.a == OP_READ:
            addr = self.regs[inst.b] + inst.d
            self.regs[inst.c] = self.memory[addr]
        elif inst.a == OP_WRITE:
            addr = self.regs[inst.b]
            self.memory[addr] = self.regs[inst.c]
        elif inst.a == OP_OR:
            self.regs[inst.b] = self.regs[inst.b] | self.memory[inst.c]

    def run_binary(self, data: bytes) -> None:
        """Загружает байты в память и выполняет команды по порядку."""
        for i, byte in enumerate(data):
            self.memory[i] = byte
        pc = 0
        limit = len(data)
        while pc < limit:
            size = OPCODE_SIZE_MAP[data[pc]]
            inst = decode_instruction(data[pc:pc + size])
            self.execute(inst)
            pc += size

    def dump_xml(self, path: str, start: int, end: int) -> None:
        """Сохраняет дамп диапазона памяти в формате XML."""
        root = ET.Element('memory', start=str(start), end=str(end))
        for addr in range(start, end + 1):
            cell = ET.SubElement(root, 'cell', address=str(addr))
            cell.text = str(self.memory[addr])
        tree = ET.ElementTree(root)
        tree.write(path, encoding='utf-8', xml_declaration=True)


def main(argv: Optional[List[str]] = None) -> int:
    """Точка входа интерпретатора."""
    parser = argparse.ArgumentParser(description='Интерпретатор УВМ.')
    parser.add_argument('binary', help='Бинарный файл программы.')
    parser.add_argument('dump', help='Путь к XML-дампу памяти.')
    parser.add_argument('start', type=int, help='Начальный адрес.')
    parser.add_argument('end', type=int, help='Конечный адрес.')
    args = parser.parse_args(argv)
    data = Path(args.binary).read_bytes()
    vm = UVM()
    vm.run_binary(data)
    vm.dump_xml(args.dump, args.start, args.end)
    return EXIT_OK


if __name__ == '__main__':
    sys.exit(main())
