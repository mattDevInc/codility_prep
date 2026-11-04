a = [2, 3, -1]

def find_missing (A) :
    seen = set(A)
    for i in range(1, len(A) + 2):
        if i not in seen:
            return i

print(find_missing(a))