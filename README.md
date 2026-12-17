# Ассемблер и интерпретатор УВМ (ПР №3, Вариант 18)

Учебная виртуальная машина с объединенной памятью команд и данных,
традиционным текстовым ассемблером и дампом памяти в формате **XML**.

## Язык ассемблера

- `LOAD B, C` — загрузка константы `C` в регистр `B` (A=16, 6 байт).
- `READ B, C, D` — чтение `mem[reg[B] + D]` в `reg[C]` (A=78, 5 байт).
- `WRITE B, C` — запись `reg[C]` в `mem[reg[B]]` (A=163, 3 байта).
- `OR B, C` — `reg[B] = reg[B] | mem[C]` (A=19, 5 байт).

## Запуск и тестирование

    python -m src.assembler programs/spec_tests.asm out.bin --test
    python -m src.assembler programs/vector_or_1.asm prog.bin
    python -m src.interpreter prog.bin dump.xml 540 546
    python -m unittest discover -s tests
