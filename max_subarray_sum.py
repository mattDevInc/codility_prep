a = [-2, 1, -3, 4, -1, 2, 1, -5, 4]

# deciding whether to extend or restart

def max_subarray (A) :
    if not A :
        return 0
    
    dp = [0] * len(A)
    dp[0] = A[0]

    for i in range(1, len(A)) :
        dp[i] = max(A[i], A[i] + dp[i - 1])

    return max(dp)


print(max_subarray(a))