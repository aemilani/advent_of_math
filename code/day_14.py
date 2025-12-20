def challenger():
    res = []
    for a in range(1, 10):
        for b in range(10):
            n = str(a) + str(b)
            while len(set(list(n))) < 6 and len(n) < 10:
                x, y = int(n[-2]), int(n[-1])
                n += str(x + y)
            res.append(int(n))

    return min(res)


def mastermind():
    res = []
    for a in range(1, 10):
        for b in range(10):
            n = str(a) + str(b)
            n_new = n
            while len(set([f'{n_new[i]}{n_new[i+1]}' for i in range(len(n_new) - 1)])) == len(
                    [f'{n_new[i]}{n_new[i+1]}' for i in range(len(n_new) - 1)]):
                n = n_new
                x, y = int(n[-2]), int(n[-1])
                n_new = n + str(x + y)
            valid = True
            for i in range(10):
                if str(i) not in n:
                    valid = False
                    break
            if valid:
                res.append(int(n))
    return res


if __name__ == '__main__':
    print(f'Challenger solution: {challenger()}')
    mastermind_solution = mastermind()
    print(f'Mastermind solution: {mastermind_solution} -> {len(mastermind_solution)}')