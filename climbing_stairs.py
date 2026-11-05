def climbing_stairs (n) :
    if n == 0 :
        return 1
    
    if n <= 2 :
        return n
    
    dp = [0] * (n + 1)
    dp[0] = 0
    dp[1] = 1
    dp[2] = 2

    for x in range(3, len(dp)) :
        dp[x] = dp[x - 2] + dp[x - 1]
        
    return dp[-1]

print(climbing_stairs(4))