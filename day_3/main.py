import math
from pathlib import Path

def artificial_forests_expert(forest: str):
    res = 0
    n = int(math.sqrt(len(forest)))
    if n <= 1:
        return 0
    for j in range(n-1):
        for i in range(n-1):
            curr = i+j*n
            if forest[curr] == '#':
                k = 1
                for k in range(1, n-i):
                    for h in range(0, min(i, n - 1 - j - k) + 1):
                        if forest[curr + k + h*n] == '#' and forest[curr - h + n*k] == '#' and forest[curr - h + n*k + k + n*h] == '#':
                            res += 1
    return res


if __name__ == "__main__":
      forest = (Path(__file__).parent / "input.txt").read_text().replace("\n", "")
      print(artificial_forests_expert(forest))