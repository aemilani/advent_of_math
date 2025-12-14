import matplotlib.pyplot as plt
from random import randint
from typing import List


def sample_digits(n_digits: int) -> List[int]:
    return [(-1) ** i * randint(0, 9) for i in range(n_digits)]


def sample_digit_sums(n_digits: int, n_sums: int) -> List[int]:
    return [sum(sample_digits(n_digits)) for _ in range(n_sums)]


if __name__ == '__main__':
    sums = sample_digit_sums(1000, 10000)
    rs = [s % 11 for s in sums]

    fig, ax = plt.subplots(1, 2, figsize=(12, 4))
    ax[0].hist(sums, bins=30)
    ax[0].set_title('Sum')
    ax[1].hist(rs, bins=11)
    ax[1].set_title('Sum mod 11')
    plt.show()