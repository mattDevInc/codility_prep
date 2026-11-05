weights = [2, 3, 4, 5]
values  = [3, 4, 5, 6]
w = 5

# Python will interpret a negative index as counting
# backwards from the end of the list, which is not what we want.
# Master Oogway

def binary_knapsack (weights_, values_, W) :
    if not weights_ or not values_ :
        return 0
    
    if W < 1 :
        return 0
    
    # a way to make 2 dimensional array
    dp = [[0] * (W + 1) for n in range(len(values_) + 1)]
    for i in range(1, len(dp)) :
        for w in range(0, len(dp[0])) :
            take = 0
            # only consider taking if the weight is less or equal capacity
            if weights_[i - 1] <= w :
                take = values_[i - 1] + dp[i - 1][w - weights_[i - 1]]

            dp[i][w] = max(dp[i - 1][w], take)

    # answer is the cell in the last row and column
    return dp[-1][-1]

print(binary_knapsack(weights, values, w))