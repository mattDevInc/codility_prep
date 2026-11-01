a = [11, 15, 7, 2]
t = 9

def two_sum (A, T) :
    hashed = {}
    for i, v in enumerate(A) :
        if v not in hashed :
            hashed[v] = i

    for k, v in hashed.items() :
        remainder = T - k
        if remainder in hashed :
            return (v, hashed[remainder])

    return (- 1, - 1)

print(two_sum(a, t))

def two_sum_optim (A, T) :
    hashed = {}
    for i, v in enumerate(A) :
        remainder = T - v

        if remainder in hashed :
            return (i, hashed[remainder])

        if v not in hashed :
            hashed[v] = i

    return (- 1, - 1)

print(two_sum_optim(a, t))