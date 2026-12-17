"""CLI-ассемблер УВМ (Этап 1: промежуточное представление)."""

import argparse
from pathlib import Path
import sys
from typing import List, Optional

from src.spec import Instruction, MNEMONIC_TO_OP, OP_READ

EXIT_OK = 0
EXIT_ERR = 1


def parse_line(line: str) -> Optional[Instruction]:
    """Разбирает одну строку ассемблера в объект Instruction."""
    clean = line.split('#', 1)[0].split(';', 1)[0].strip()
    if not clean:
        return None
    parts = clean.replace(',', ' ').split()
    mnemonic = parts[0].upper()
    opcode = MNEMONIC_TO_OP.get(mnemonic)
    if opcode is None:
        raise ValueError(f'Неизвестная команда: {mnemonic}')
    nums = [int(tok, 0) for tok in parts[1:]]
    if opcode == OP_READ:
        return Instruction(a=opcode, b=nums[0], c=nums[1], d=nums[2])
    return Instruction(a=opcode, b=nums[0], c=nums[1])


def assemble_text(text: str) -> List[Instruction]:
    """Транслирует текст программы в список инструкций."""
    result: List[Instruction] = []
    for line in text.splitlines():
        inst = parse_line(line)
        if inst is not None:
            result.append(inst)
    return result


def main(argv: Optional[List[str]] = None) -> int:
    """Точка входа ассемблера."""
    parser = argparse.ArgumentParser(description='Ассемблер УВМ.')
    parser.add_argument('source', help='Исходный файл .asm.')
    parser.add_argument('output', help='Выходной бинарный файл.')
    parser.add_argument('--test', action='store_true', help='Тест.')
    args = parser.parse_args(argv)
    text = Path(args.source).read_text(encoding='utf-8')
    program = assemble_text(text)
    if args.test:
        for inst in program:
            print(inst.format_fields())
    return EXIT_OK


if __name__ == '__main__':
    sys.exit(main())
