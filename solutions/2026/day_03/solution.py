# Generated using @xavdid's AoC Python Template: https://github.com/xavdid/advent-of-code-python-template

# puzzle prompt: https://adventofcode.com/2026/day/3


import numpy as np

from ...base import StrSplitSolution, answer


class Solution(StrSplitSolution):
    _year = 2026
    _day = 3

    @answer(355)
    def part_1(self) -> int:
        matrix = np.array([list(line) for line in self.input], dtype=str)
        max_x, max_y = np.shape(matrix)
        # print(f"Matrix shape: {matrix.shape}, max_x: {max_x}, max_y: {max_y}")
        results = 0

        for index, value in np.ndenumerate(matrix):
            x, y = index
            # ignore empty cells
            if value == ".":
                # print(f"Skipping empty cell {value} at (x {x}, y {y})")
                continue
            # print(f"Found {value} at (x {x}, y {y})")
            for seek in range(1, min(max_x, max_y)):
                if x + seek >= max_x:
                    # print(f"Skipping seek {seek} for (x {x}, y {y}) due to x bounds")
                    continue
                if y + seek >= max_y:
                    # print(f"Skipping seek {seek} for (x {x}, y {y}) due to y bounds")
                    continue
                # print(
                #     f"Seeking square of size {seek} from (x {x}, y {y}) to (x {x + seek}, y {y + seek})"
                # )
                if matrix[x + seek][y + seek] == ".":
                    continue
                if matrix[x][y + seek] == ".":
                    continue
                if matrix[x + seek][y] == ".":
                    continue
                # print(
                #     f"Found a square at (TL {x}, {y}), (TR {x + seek}, {y}), (BR {x}, {y + seek}), (BL {x + seek}, {y + seek})"
                # )
                results += 1
        return results

    # @answer(1234)
    def part_2(self) -> int:
        pass

    # @answer((1234, 4567))
    # def solve(self) -> tuple[int, int]:
    #     pass
