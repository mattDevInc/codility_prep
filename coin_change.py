coins = [1, 2, 5]
amount = 11

def fewest_coins (c, a) :
    dp =  [float("inf")] * (a + 1)
    dp[0] = 0

    for d in range(1, len(dp)) :
        for coin in c :
            if coin <= d :
                dp[d] = min(dp[d], dp[d - coin] + 1)
            
    if dp[-1] == float("inf") :
        return - 1
    
    return dp[-1]

print(fewest_coins(coins, amount))
        