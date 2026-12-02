# Generated using @xavdid's AoC Python Template: https://github.com/xavdid/advent-of-code-python-template

# puzzle prompt: https://adventofcode.com/2026/day/1

from collections import Counter

from ...base import StrSplitSolution, answer


class Solution(StrSplitSolution):
    _year = 2026
    _day = 1

    @answer((16309368, 60294190))
    def solve(self) -> tuple[int, int]:
        counter = Counter(self.input)
        most_common = counter.most_common(3)
        part_1 = (
            int(most_common[0][0]) * int(most_common[1][0]) * int(most_common[2][0])
        )
        least_common = counter.most_common()[:-4:-1]
        part_2 = (
            int(least_common[0][0]) * int(least_common[1][0]) * int(least_common[2][0])
        )
        return part_1, part_2

    # def show_input(self):
    #     print(f"\n{self.input} (type: {type(self.input)})\n")


# Solution().show_input()
