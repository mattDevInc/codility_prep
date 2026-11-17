a = [4, 2, 4, 1, 3, 5]
a1 = [1, 3, 2]
a2 = [1, 2, 3, 4]

def solution (A) :
    moves = 0
    saved_increase = 0
    for i in range(1, len(A)) :
        if A[i] <= A[i - 1] :
            required_increase =  A[i - 1] - A[i] + 1

            if required_increase <= saved_increase :
                A[i] += saved_increase
            else :
                A[i] += required_increase
                saved_increase = required_increase
                moves += 1
            
    return moves

print(solution(a))