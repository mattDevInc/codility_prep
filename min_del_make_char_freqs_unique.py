s = "aaabbbcc"
s1 = "aab"
s2 = "ceabaacb"

def solution (s) :
    freqs = set()
    for i in s :
        freqs = {}
        for i in s :
            if i not in freqs :
                freqs[i] = 1
            else :
                freqs[i] += 1

        for i in s :
            