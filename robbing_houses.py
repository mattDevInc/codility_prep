a = [2, 7, 9, 3, 1]

def house_robber(A):
    if not A :
        return 0

    if len(A) == 1 :
        return A[0]

    dp = [0] * len(A)
    dp[0] = A[0]
    dp[1] = max(A[0], A[1])

    for x in range(2, len(dp)) :
        dp[x] = max(dp[x - 1], A[x] + dp[x - 2])

    return dp[-1]

print(house_robber(a))