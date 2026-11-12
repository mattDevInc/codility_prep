a = [5, 1, 2, 10, 6]
a1 = [4, 4, 4, 4]
a2 = [0]

def solution (A) :
    if not A :
        return 0

    if len(A) < 2 :
        return A[0]

    dp = [0] * (len(A) + 1)
    dp[1] = A[0]

    for i in range(2, len(dp)) :
        dp[i] = max(dp[i - 1], dp[i - 2] + A[i - 1])

    return dp[- 1]

print(solution(a2))