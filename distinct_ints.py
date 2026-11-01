a = [2, 4, 5, 4, 4, 8, 8, 8, 9, 1, 1, 1, 1, 2, 2, 7]

def find_distinct_vals (A) :
    unique = 0
    seen = set()
    for i in A :
        if i not in seen :
            unique += 1
            seen.add(i)

    return unique

print(find_distinct_vals(a))

# optimal?
def find_distinct_vals(A):
    return len(set(A))

print(find_distinct_vals(a))