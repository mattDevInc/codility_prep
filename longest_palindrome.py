werd = "abccccdd"

def longest_palindrome(s) :
    longest = 0
    freqs = {}
    highest_odd_freq = 0
    highest_odd_k = None
    for i in s :
        if i not in freqs :
            freqs[i] = 1
        else :
            freqs[i] += 1

    # for odd palindrome
    for i in freqs :
        if freqs[i] % 2 != 0 and freqs[i] > highest_odd_freq :
                    highest_odd_freq = freqs[i]
                    highest_odd_k = i
    longest += highest_odd_freq
    if highest_odd_k != None :
         freqs.pop(highest_odd_k)

    # find all chars that are multiple of 2
    for i in freqs :
         if freqs[i] % 2 == 0 :
              longest += freqs[i]

    return longest

longest_palindrome("abba")

def longest_palindrome_optim (s) :
    longest = 0
    freqs = {}
    odd_exists = False
    for i in s :
        if i not in freqs :
            freqs[i] = 1
        else :
            freqs[i] += 1   

    for i in freqs :
        if freqs[i] % 2 == 0 :
            longest += freqs[i]
        else :
            longest += freqs[i] - 1
            odd_exists = True

    if odd_exists :
        longest += 1

    return longest

print(longest_palindrome_optim(werd))