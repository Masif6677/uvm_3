"""Модульные тесты ассемблера и интерпретатора УВМ (Вариант 18)."""

import unittest

from src.assembler import assemble_text, assemble_to_bytes
from src.interpreter import UVM
from src.spec import Instruction, encode_instruction


class TestUVM(unittest.TestCase):
    """Проверяет кодирование и выполнение команд спецификации."""

    def test_spec_bytes(self) -> None:
        """Сверяет байты с эталонами из спецификации."""
        self.assertEqual(
            encode_instruction(Instruction(16, 13, 428)),
            bytes([0x10, 0x8D, 0x35, 0x00, 0x00, 0x00]),
        )
        self.assertEqual(
            encode_instruction(Instruction(78, 28, 12, 1019)),
            bytes([0x4E, 0x9C, 0xED, 0x0F, 0x00]),
        )
        self.assertEqual(
            encode_instruction(Instruction(163, 4, 9)),
            bytes([0xA3, 0x24, 0x01]),
        )
        self.assertEqual(
            encode_instruction(Instruction(19, 13, 879)),
            bytes([0x13, 0xED, 0x6D, 0x00, 0x00]),
        )

    def test_or_execution(self) -> None:
        """Проверяет вычисление побитового ИЛИ в интерпретаторе."""
        src = (
            'LOAD 1, 500\nLOAD 2, 0b1010\nWRITE 1, 2\n'
            'LOAD 3, 0b1100\nOR 3, 500\nLOAD 4, 501\nWRITE 4, 3\n'
        )
        binary = assemble_to_bytes(assemble_text(src))
        vm = UVM()
        vm.run_binary(binary)
        self.assertEqual(vm.memory[501], 0b1110)


if __name__ == '__main__':
    unittest.main()
