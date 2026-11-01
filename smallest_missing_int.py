a = [1, 3, 6, 4, -4, 5]
# only partially correct
def solution (A) :
    positives = []
    for i in A :
        if i > 0 :
            positives.append(i)

    if len(positives) == 0 :
        return 1
    
    min_a = min(positives)
    max_a = max(positives)
    range_a = range(min_a, max_a + 1)   # this is the problem
    present = set(positives)
    lowest_not_present = float("inf")
    present_counter = 0
    for i in range_a :
        if i not in present and i < lowest_not_present :
            lowest_not_present = i
        present_counter += 1

    if present_counter == len(present) :
        if min_a > 1 :
            return min_a - 1
        else :
            return max_a + 1
    else :
        return lowest_not_present

print(solution(a))