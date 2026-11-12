a = [2, 3, 1, 5, 1]
t = 5
a1 = [1, -1, 1, 1]
t1 = 1
a3 = [1, 2, 3, 2]
t3 = 3
a4 = [0, 0, 0]
t4 = 0

# the dictionary isn't just storing values. It's storing the number of ways a previous state has occurred
# - Master Shifu

def calculate_subarray_sum (A, T) :
    prefix_sum = 0
    encounterd_sums = {0:1}
    target_met = 0
    for i in A :
        prefix_sum += i

        diff = prefix_sum - T
        if diff in encounterd_sums :
            target_met += encounterd_sums[diff]

        if prefix_sum not in encounterd_sums :
            encounterd_sums[prefix_sum] = 1
        else :
            encounterd_sums[prefix_sum] += 1

    return target_met

print(calculate_subarray_sum(a4, t4))