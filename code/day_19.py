import numpy as np
from itertools import permutations


def get_landing_stone(n_stones: int, start: int, step: int) -> int:
    return (start + step) % n_stones


def mastermind() -> int:
    n_stones = 10
    n_jumps = n_stones - 1
    jumps = range(1, n_jumps + 1)

    res = []
    for j in permutations(jumps, n_jumps):
        if set(np.cumsum(j) % n_stones) == set(range(1, n_stones)):
            res.append(int(''.join([str(ji) for ji in j])))

    return min(res)


if __name__ == '__main__':
    print(mastermind())