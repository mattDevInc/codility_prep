# case where it is possible to make profit
b = [3, 1, 5, 10]
# case where it is impossible to make profit
b2 = [3, 2, 1]

def max_profit (A) :
    # find maximum negative difference moving from left to right
    max_diff = 0
    index_l = 0
    index = 0
    for i in A :
        index_l += 1
        index = index_l + 1
        while index < len(A) :
            diff = i - A[index]
            index += 1
            if diff < max_diff :
                max_diff = diff
    return abs(max_diff)

#print(max_profit(b2))

# enumerate let's take a collection and loop over it and keeping the counter and the value
# for i, val in enumerate (A) :
# for each value you will be able to access the value itself and it's corresponding counter

# optimal solution
def max_profit_optim (A) :
    min_price = A[0]
    max_profit = 0

    for price in A:
        if price < min_price :
            min_price = price
        else :
            profit = abs(min_price - price)
            if profit > max_profit :
                max_profit = profit

    return max_profit

print(max_profit_optim(b))