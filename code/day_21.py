def is_power_of_two(n):
    """
    Checks if n is a power of two using bitwise operation.
    Powers of two in binary are 10, 100, 1000...
    n & (n-1) will always be 0 for powers of two.
    """
    return (n > 0) and (n & (n - 1) == 0)


def is_series_sum_brute_force(n):
    """
    Brute force search to see if n is the sum of
    TWO OR MORE consecutive integers.
    """
    # Range limit: We stop start at n // 2 because
    # (n//2 + 1) + (n//2 + 2) is always > n.
    for start in range(1, (n // 2) + 2):
        current_sum = 0
        count = 0

        for i in range(start, n + 1):
            current_sum += i
            count += 1

            if current_sum == n and count >= 2:
                return True

            if current_sum > n:
                break

    return False


def verify_conjecture(limit):
    print(f"--- Starting Brute Force Search (Range 1 to {limit}) ---")

    neither_count = 0
    both_count = 0

    for n in range(1, limit + 1):
        power_two = is_power_of_two(n)
        series_sum = is_series_sum_brute_force(n)

        # Check for the "Neither" Case
        if not power_two and not series_sum:
            print(f"[FAIL] Found a number that is NEITHER: {n}")
            neither_count += 1

        # Check for the "Both" Case
        if power_two and series_sum:
            print(f"[FAIL] Found a number that is BOTH: {n}")
            both_count += 1

    # Final Report
    if neither_count == 0 and both_count == 0:
        print("\n[SUCCESS] Verified!")
        print("1. No numbers found that are NEITHER a power of two nor a series sum.")
        print("2. No numbers found that are BOTH a power of two and a series sum.")
    else:
        print(f"\nSearch complete. Found {neither_count} 'neither' and {both_count} 'both'.")


if __name__ == "__main__":
    verify_conjecture(1000)
