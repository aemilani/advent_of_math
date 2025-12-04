from typing import List


def sum_digits(m: int) -> int:
    return sum([int(a) for a in str(m)])


def special_numbers() -> List[int]:
    l = []
    for m in range(10000):
        if m == sum_digits(m) ** 2:
            l.append(m)
    return l


if __name__ == "__main__":
    ns = special_numbers()
    print(f"All special numbers: {ns}")
    print(f"Challenger solution: {ns[2]}")
    print(f"Mastermind solution: {ns[-1]}")
