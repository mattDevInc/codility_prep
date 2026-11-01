b = [3, 5, 8, 3, 5, 8, 4, 4, 4, 4, 8, 8, 8]

def find_int_not_twice (A) :
    seen_unique = set()
    expected = 0
    actual = sum(A)
    for a in A :
        if a not in seen_unique :
            expected += 2 * a
            seen_unique.add(a)

    missing_int = expected - actual
    return missing_int