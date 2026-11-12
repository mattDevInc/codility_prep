a = [1, 2, 5]
t = 11
# one of the constraints says that 1 is always an available denomination

def solution (A, T) :
    dp = [float("inf")] * (T + 1)
    dp[0] = 0

    for i in range(1, len(dp)) :
        for j in A :
            if j <= i :
                dp[i] = min(dp[i - j] + 1, dp[i])

    if dp[-1] == float("inf") :
        return - 1
    else :
        return dp[T]

print(solution([1, 2, 5], 11))