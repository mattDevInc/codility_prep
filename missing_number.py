a = [1, 3, 5, 6, 4]

def find_missing (A) :
    max_n = len(A)
    check = [False for n in range(max_n + 1)]
    for a in range(len(A)) :
        check[A[a] - 1] = True

    for c in range(len(check)):
        if check[c] == False :
            return c + 1

print(find_missing(a))