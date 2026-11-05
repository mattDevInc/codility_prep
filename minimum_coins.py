c = [1, 5 , 10, 25]
a = 36
c1 = [1, 3, 4]
a1 = 6
# choosing among multiple possible previous states
def find_min_coins(coins, amount):
    dp = [float("inf")] * (amount + 1)
    dp[0] = 0

    for x in range(1, amount + 1):
        for coin in coins:
            if coin <= x:
                dp[x] = min(dp[x], dp[x - coin] + 1)

    if dp[amount] == float("inf"):
        return -1

    return dp[amount]



find_min_coins(c1, a1) 
        