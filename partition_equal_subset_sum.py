a = [1, 5, 11, 5]

def can_partition (A) :
    if len(A) < 2 :
        return False
    
    total = sum(A)
    if total % 2 != 0 :
        return False
    
    target = total // 2 # integer division
    dp = [False] * (target + 1)
    dp[0] = True
    for num in A :
        for s in range(target, num - 1, - 1) :
            if dp[s- num] :
                dp[s] = True

    return dp[target]

print(can_partition(a))
