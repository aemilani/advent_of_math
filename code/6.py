from typing import List


def squares() -> List[int]:
    l = []
    for i in range(1, 100):
        for j in range(i + 1, 100):
            diff = j ** 3 - i ** 3
            root = int(diff ** 0.5)
            if root ** 2 == diff:
                l.append(diff)
    l = sorted(l)
    return l


if __name__ == '__main__':
    list_squares = squares()
    print(f'List of several initial cases: {list_squares}')
    print(f'Challenger solution: {list_squares[0]}')
