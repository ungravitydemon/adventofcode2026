# Generated using @xavdid's AoC Python Template: https://github.com/xavdid/advent-of-code-python-template

# puzzle prompt: https://adventofcode.com/2026/day/2

from collections import Counter

from ...base import TextSolution, answer


class Solution(TextSolution):
    _year = 2026
    _day = 2

    @answer(3492)
    def part_1(self) -> int:
        letters = "roygbv"
        pos = {ch: i for i, ch in enumerate(letters)}  # {'a': 0, 'b': 1, ...}
        n = len(letters)
        cmd = list(self.input)
        # print(f"cmd: {cmd}")
        current = "r"
        # print(f"starting at: {current}")
        distance_total = 0

        while len(cmd) > 0:
            nxt_cmd = cmd.pop(0)
            # print(f"current: {current}, next: {nxt_cmd}")
            distance = (pos[nxt_cmd] - pos[current]) % n
            if distance == 0:
                distance = 6
            # print(f"{current} -> {nxt_cmd}: {distance}")
            current = nxt_cmd
            distance_total += distance

        return distance_total

    @answer(5749)
    def part_2(self) -> int:
        letters = "roygbv"
        counter = Counter(self.input)
        print(f"counter: {counter}")
        distance_total = 0
        current = "r"

        for ltr in list(letters):
            if ltr == current:
                distance_total += 6
            else:
                distance_total += 5

            distance_total += (counter[ltr] - 1) * 6

            current = ltr

        return distance_total

    # @answer((1234, 4567))
    # def solve(self) -> tuple[int, int]:
    #     pass
