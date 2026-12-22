from dataclasses import dataclass
from itertools import product

@dataclass
class BtnAppend:
    value: int

    def apply(self, x: int) -> int:
        return self.value if x == 0 else x * 10 + self.value

@dataclass
class BtnMul:
    multiplier: int

    def apply(self, x: int) -> int:
        return x * self.multiplier

@dataclass
class BtnDiv:
    divisor: int

    def apply(self, x: int) -> int:
        return x // self.divisor

@dataclass
class BtnReplace:
    a: int
    b: int

    def apply(self, x: int) -> int:
        if x == 0:
            return self.b

        digits_backwards = []
        while x > 0:
            digits_backwards.append(x % 10)
            x = x // 10

        new_value = 0
        for d in reversed(digits_backwards):
            if d == self.a:
                d = self.b
            new_value *= 10
            new_value += d
        return new_value

@dataclass
class BtnOct:
    def apply(self, x: int) -> int:
        octal = 0
        place = 1
        while x > 0:
            octal += (x % 8) * place
            place *= 10
            x = x // 8
        return octal

@dataclass
class BtnBksp:
    def apply(self, x: int) -> int:
        return x // 10

Button = BtnAppend | BtnMul | BtnDiv | BtnReplace | BtnOct | BtnBksp

def parse(s) -> Button:
    assert s.startswith('[') and s.endswith(']')
    inner = s[1:-1]

    if inner.isdigit():
        return BtnAppend(value=int(inner))

    if inner.startswith('*'):
        return BtnMul(multiplier=int(inner[1:]))

    if inner.startswith('/'):
        return BtnDiv(divisor=int(inner[1:]))

    if "->" in inner:
        a, b = inner.split("->")
        return BtnReplace(a=int(a), b=int(b))

    if inner == "oct":
        return BtnOct()

    if inner == "bksp":
        return BtnBksp()

    raise ValueError("Invalid button format")


input_text = open("input.txt").read()

buttons = [parse(x) for x in input_text.split()]


# Part 1:

part1_possible_numbers = set()

for combo in product(buttons, repeat=3):
    value = 0
    for btn in combo:
        value = btn.apply(value)
    part1_possible_numbers.add(value)

print("Part 1 answer: " + str(sum(part1_possible_numbers)))


# Part 2:

part2_possible_numbers = set({0})

for first_btn in (b for b in buttons \
    if not isinstance(b, (BtnMul, BtnDiv,BtnOct, BtnBksp))):

    stack = [first_btn.apply(0)]
    while stack:
        value = stack.pop()

        if value > 9999 or value in part2_possible_numbers:
            continue

        part2_possible_numbers.add(value)

        for next_btn in buttons:
            stack.append(next_btn.apply(value))

print("Part 2 answer " + str(sum(part2_possible_numbers)))

