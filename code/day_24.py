def find_step_configurations(num_str: str) -> list[tuple[int, int]]:
    """
    Finds all valid step configurations for a given number string.
    Returns a list of tuples: (count_of_steps, step_size)
    """
    length = len(num_str)
    configs = []

    # We need at least 3 numbers, so we iterate through possible lengths
    # for the first number (n1) and the second number (n2).

    for i in range(1, length - 1):  # index where the first number ends
        for j in range(i + 1, length):  # index where the second number ends

            s1 = num_str[:i]
            s2 = num_str[i:j]

            # Skip numbers with leading zeros (unless the number is just "0")
            if (len(s1) > 1 and s1.startswith('0')) or (len(s2) > 1 and s2.startswith('0')):
                continue

            n1 = int(s1)
            n2 = int(s2)

            if n2 <= n1:
                continue  # Must be strictly increasing

            step = n2 - n1

            # Now we define the expected sequence based on n1 and n2
            current_n = n2
            current_idx = j
            steps_count = 2  # We already have n1 and n2
            valid_sequence = True

            while current_idx < length:
                next_val = current_n + step
                next_s = str(next_val)

                # Check if the remaining string starts with the next expected number
                if num_str.startswith(next_s, current_idx):
                    current_n = next_val
                    current_idx += len(next_s)
                    steps_count += 1
                else:
                    valid_sequence = False
                    break

            # If we reached the exact end of the string and have at least 3 numbers
            if valid_sequence and steps_count >= 3:
                configs.append((steps_count, step))

    return configs


def challenger() -> int | None:
    # Start searching from 3-digit numbers (minimum required for 3 steps)
    num = 100

    while True:
        s_num = str(num)
        configs = find_step_configurations(s_num)

        if len(configs) >= 2:
            unique_configs = set(configs)
            if len(unique_configs) == 2:
                return num
        num += 1

        if num > 1000000:
            print("Search limit reached.")
            break


def mastermind() -> int | None:
    # Start searching from 3-digit numbers (minimum required for 3 steps)
    num = 100

    while True:
        s_num = str(num)
        configs = find_step_configurations(s_num)

        if len(configs) >= 2:
            unique_configs = set(configs)
            if len(unique_configs) == 2 and list(unique_configs)[0][0] == list(unique_configs)[1][0]:
                return num
        num += 1

        if num > 1000000:
            print("Search limit reached.")
            break


if __name__ == "__main__":
    print(f'Challenger solution: {challenger()}')
    print(f'Mastermind solution: {mastermind()}')
