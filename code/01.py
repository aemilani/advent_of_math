from typing import List


def challenger() -> List[int]:
    """
    Search for step-numbers defined as concatenation of:
      a, a+step, a+2*step, ... (at least 3 terms),
    where each term is an integer (might be multi-digit).
    Returns the 5 smallest concatenated integers divisible by 5.

    The search bounds (max_a, max_step, max_terms, max_total_digits)
    are chosen large enough to find the smallest few solutions quickly.
    """
    results = set()

    for a in range(1, 501):
        for step in range(1, 501):
            concat = []
            total_str = ""
            for t in range(12):
                term = a + t * step
                total_str += str(term)
                concat.append(term)
                # only consider concatenations with at least 3 terms
                if len(concat) >= 3:
                    if len(total_str) > 18:
                        break
                    n = int(total_str)
                    if n % 5 == 0:
                        results.add(n)
            # next step
    # sort and return the k smallest
    sorted_results = sorted(results)
    return sorted_results[:5]


def mastermind() -> List[int]:
    """
    Search for step-numbers defined as concatenation of:
      a, a+step, a+2*step, ... (at least 3 terms),
    where each term is an integer (might be multi-digit).
    Returns the 5 smallest concatenated integers divisible by 11.

    The search bounds (max_a, max_step, max_terms, max_total_digits)
    are chosen large enough to find the smallest few solutions quickly.
    """
    results = set()

    for a in range(1, 501):
        for step in range(1, 501):
            concat = []
            total_str = ""
            for t in range(12):
                term = a + t * step
                total_str += str(term)
                concat.append(term)
                # only consider concatenations with at least 3 terms
                if len(concat) >= 3:
                    if len(total_str) > 18:
                        break
                    n = int(total_str)
                    if n % 11 == 0:
                        results.add(n)
            # next step
    # sort and return the k smallest
    sorted_results = sorted(results)
    return sorted_results[:5]


if __name__ == "__main__":
    print(f"Challenger solution: {challenger()}")
    print(f"Mastermind solution: {mastermind()}")
