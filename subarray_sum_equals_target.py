a = [1, 2, 3, 4, 2, 1]
t = 5

def calculate_subarray_sum (A, T) :
    prefix_sum = 0
    encounterd_sums = {}
    target_met = 0
    for i in A :
        prefix_sum += i
        if prefix_sum not in encounterd_sums :
            encounterd_sums[prefix_sum] = 1
        else :
            encounterd_sums[prefix_sum] += 1

    print(encounterd_sums)
    return target_met

print(calculate_subarray_sum(a, t))