a = "ABCDGH"
b = "AEDFHR"
a1 = ""
b1 = "ABC"
a2 = "AGGTAB"
b2 = "GXTXAYB"
a3 = "ABC"
b3 = "DEF"

def find_longest_common_seq (A, B) :
    dp = [[0] * (len(B) + 1) for n in range(len(A) + 1)]

    for i in range(1, len(dp)) :
        for j in range(1, len(dp[0])) :
            if A[i - 1] == B[j - 1] :
                dp[i][j] = dp[i - 1][j - 1] + 1
            else :
                dp[i][j] = max(dp[i][j - 1], dp[i - 1][j])
        
    return dp[-1][-1]

print(find_longest_common_seq(a3, b3))