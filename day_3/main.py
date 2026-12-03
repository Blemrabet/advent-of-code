import math
from pathlib import Path

def artificial_forests_expert(forest: str):
    res = 0
    n = int(math.sqrt(len(forest)))
    if n <= 1:
        return 0
    for y in range(n-1):
        for x in range(n-1):
            curr = x + y*n
            if forest[curr] == '#':
                for dx in range(1, n - x):
                    for dy in range(0, min(x, n - 1 - y - dx) + 1):
                        if forest[curr + dx + dy*n] == '#' and forest[curr - dy + n*dx] == '#' and forest[curr - dy + n*dx + dx + n*dy] == '#':
                            res += 1
    return res


if __name__ == "__main__":
      forest = (Path(__file__).parent / "input.txt").read_text().replace("\n", "")
      print(artificial_forests_expert(forest))