a = [1, 5, 3, 4, 2, 5]
k = 2
a1 = [1, 1, 2, 2, 3, 3]
k1 = 1
a2 = [-5, -3, -1, 0, 2, 4, 4, 6]
k2 = 2

# works for non-negative k
def find_distinct_pairs_for_diff (A, K) :
    pairs = 0
    unique_nums = set(A)

    for b in unique_nums :        
        a = b - K
        if a in unique_nums :
            pairs += 1

    return pairs

print(find_distinct_pairs_for_diff(a2, k2))