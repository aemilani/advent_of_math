from collections import deque


def single_digit_divisors(n):
    n = abs(n)
    divs = set()
    for i in range(1, 10):
        if n % i == 0:
            divs.add(i)
    return sorted(divs)


def challenger() -> int:
    digits = [str(i) for i in range(1, 10)]
    queue = deque(digits)
    results = []
    while queue:
        elem = int(queue[0])
        queue.popleft()
        divs = single_digit_divisors(elem)
        divs = set([str(d) for d in divs]) - set([e for e in str(elem)])
        if len(divs) == 0:
            results.append(elem)
            continue
        for d in divs:
            queue.append(str(elem) + str(d))
    return max(results)


def mastermind() -> int:
    digits = [str(i) for i in range(10)]
    queue = deque(digits)
    results = []
    while queue:
        elem = int(queue[0])
        queue.popleft()
        divs = single_digit_divisors(elem)
        divs = set([str(d) for d in divs]) - set([e for e in str(elem)])
        if len(divs) == 0:
            results.append(elem)
            continue
        for d in divs:
            queue.append(str(d) + str(elem))
    return max(results)


if __name__ == '__main__':
    print(f'Challenger solution: {challenger()}')
    print(f'Mastermind solution: {mastermind()}')
