a = [0, 0, 0]
t = 0

def find_balanced_transactions (A, T) :
    roll_sum = 0
    prefix_sums = {0: 1}
    balanced_found = 0

    for i in A :
        roll_sum += i
        diff = roll_sum - T
        if diff in prefix_sums :
            balanced_found += prefix_sums[diff]

        if roll_sum not in prefix_sums :
            prefix_sums[roll_sum] = 1
        else :
            prefix_sums[roll_sum] += 1

    return balanced_found

find_balanced_transactions(a, t)