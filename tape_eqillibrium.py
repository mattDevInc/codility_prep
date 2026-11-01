a = [-4, 2, 0, 1, -3, 2]

def calculate_equilibrium (A) :
    total_sum = sum(A)
    left_sum = 0
    difference = float("inf")
    max_moves = len(A)
    for i in range(max_moves - 1) :
        left_sum += A[i]
        diff = abs(left_sum - (total_sum - left_sum))
        if diff < difference :
            difference = diff

    return difference

print(calculate_equilibrium(a))