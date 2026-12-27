# https://adventofcode.com/2026/day/5

from collections import deque
from collections.abc import Callable
from typing import Protocol


class Button(Protocol):
    def press(self, current_display: int) -> int: ...


class AppendBtn:
    def __init__(self, value: int) -> None:
        self.value = value

    def press(self, current_display: int) -> int:
        return current_display * 10 + self.value


class MultiplyBtn:
    def __init__(self, value: int) -> None:
        self.value = value

    def press(self, current_display: int) -> int:
        return current_display * self.value


class DivideBtn:
    def __init__(self, value: int) -> None:
        assert value != 0
        self.value = value

    def press(self, current_display: int) -> int:
        return current_display // self.value


class ReplaceBtn:
    def __init__(self, old: str, new: str) -> None:
        self.old = old
        self.new = new

    def press(self, current_display: int) -> int:
        return int(str(current_display).replace(self.old, self.new))


class OctBtn:
    def press(self, current_display: int) -> int:
        return int(oct(current_display)[2:])


class BkspBtn:
    def press(self, current_display: int) -> int:
        return current_display // 10


def read_inputs(filepath) -> list[Button]:
    with open(filepath) as file:
        raw = file.readline().strip()

    buttons: list[Button] = []

    for opstr in raw.split(" "):
        opstr = opstr[1:-1]
        if opstr == "oct":
            buttons.append(OctBtn())
        elif opstr == "bksp":
            buttons.append(BkspBtn())
        elif opstr[0] == "/":
            buttons.append(DivideBtn(int(opstr[1:])))
        elif opstr[0] == "*":
            buttons.append(MultiplyBtn(int(opstr[1:])))
        elif "->" in opstr:
            a, _, b = opstr.partition("->")
            buttons.append(ReplaceBtn(a, b))
        else:
            buttons.append(AppendBtn(int(opstr)))

    return buttons


ShouldStopFunction = Callable[[int, int], bool]


def stop_after_3_presses(depth: int, _: int) -> bool:
    return depth > 3


def stop_on_large_displays(_: int, display: int) -> bool:
    return len(str(display)) > 4


def unique_numbers_sum(buttons: list[Button], should_stop: ShouldStopFunction) -> int:
    Q = deque([(0, 0)])
    UNIQ = set()

    while Q:
        depth, value = Q.popleft()
        if value in UNIQ:
            continue
        UNIQ.add(value)

        for btn in buttons:
            new_depth, new_value = depth + 1, btn.press(value)
            if should_stop(new_depth, new_value):
                continue
            Q.append((new_depth, new_value))

    return sum(UNIQ)


def main(filepath):
    buttons = read_inputs(filepath)
    print("Part 1:", unique_numbers_sum(buttons, should_stop=stop_after_3_presses))
    print("Part 2:", unique_numbers_sum(buttons, should_stop=stop_on_large_displays))
