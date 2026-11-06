num_rows = 4

def gen_pascals_triangle (n) :
    dp = [[1] * n for n in range(1, n + 1)]
    
    for i in range(1, len(dp)) :
        for j in range(1, len(dp[i]) - 1) :
            print(dp)
            dp[i][j] = dp[i - 1][j] + dp[i - 1][j - 1]

    return dp

print(gen_pascals_triangle(num_rows))