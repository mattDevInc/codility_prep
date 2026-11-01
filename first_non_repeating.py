a = [4, 5, 1, 2, 1, 4, 5]
a1 = [7, 7, 3, 3, 9]
a2 = [1, 2, 3, 2, 1]
a3 = [4, 4, 5, 5]
# dictionary and 2 passes

def find_first_non_repeat (A) :
    non_repeats = {}
    for i, v in enumerate(A) :
        if v not in non_repeats :
            non_repeats[v] = [i]
        else :
            non_repeats[v].append(i)

    lowest_i = float("inf")
    lowest_v = None
    for k, v in non_repeats.items() :
        print(v[0])
        if len(v) < 2 and v[0] < lowest_i :
            lowest_i = v[0]
            lowest_v = k

    return lowest_v

print(find_first_non_repeat(a))

# a more optimal approach
# 1. Count how often each value occurs.
# 2. Loop through the original array to find the first value with a frequency of one.
def find_first_non_repeat_optim (A):
    frequency = {}

    for v in A:
        frequency[v] = frequency.get(v, 0) + 1

    for v in A:
        if frequency[v] == 1:
            return v

    return None