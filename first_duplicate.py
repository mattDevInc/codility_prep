a = [4, 2, 7, 2, 4, 9]

def find_first_duplicate (A) :
    seen = set()
    for i in A :
        if i not in seen :
            seen.add(i)
            continue
        else :
            return i

print(find_first_duplicate(a))