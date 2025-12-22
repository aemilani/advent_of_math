from collections import deque
from itertools import product


def single_digit_divisors(n):
    n = abs(n)
    divs = set()
    for i in range(1, 10):
        if n % i == 0:
            divs.add(i)
    return sorted(divs)


def challenger() -> int:
    queue = deque(['5'])
    results = []
    while queue:
        elem = int(queue.popleft())
        if all(n in str(elem) for n in ['1', '3', '5', '7', '9']):
            results.append(elem)
            continue
        divs = single_digit_divisors(elem)
        if len(divs) == 0 or len(str(elem)) >= 10:
            continue
        for d in divs:
            queue.append(str(elem) + str(d))
    return min(results)


def is_self_dividing_from_left(n: int) -> bool:
    s = str(n)
    for i in range(1, len(s)):
        digit = int(s[i])
        if digit == 0:
            return False
        if int(s[:i]) % digit != 0:
            return False
    return True


def is_self_dividing_from_right(n: int) -> bool:
    s = str(n)
    for i in range(len(s) - 1):
        digit = int(s[i])
        if digit == 0:
            return False
        if int(s[i + 1:]) % digit != 0:
            return False
    return True


def sequences_with_full_coverage(elements, n):
    for seq in product(elements, repeat=n):
        if set(seq) == set(elements):
            yield seq


def mastermind() -> int:
    digits_odd = [str(i) for i in [1, 3, 7, 9]]
    digits_even = [str(i) for i in [2, 4, 6, 8]]
    results = []
    found = False
    for n_digits in range(4, 10):
        for tup in sequences_with_full_coverage(digits_odd, n_digits):
            number = int(''.join(tup))
            if is_self_dividing_from_left(number) and is_self_dividing_from_right(number):
                results.append(number)
                found = True
                break
        for tup in sequences_with_full_coverage(digits_even, n_digits):
            number = int(''.join(tup))
            if is_self_dividing_from_left(number) and is_self_dividing_from_right(number):
                results.append(number)
                found = True
                break
        if found:
            break
    return min(results)


if __name__ == '__main__':
    print(f'Challenger solution: {challenger()}')
    print(f'Mastermind solution: {mastermind()}')
