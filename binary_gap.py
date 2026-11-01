n = 45343300

def get_binary_gap (N) :
    n_bin = bin(N)
    print(n_bin)
    left = - 1
    right = - 1
    counting = False
    max_diff = 0
    for i, val in enumerate(n_bin) :
        if not counting :
            if val == "1" :
                counting = True
                left = i
                right = i
        else :
            if val == "0" :
                right = i
            else :
                diff = right - left
                if diff > max_diff :
                    max_diff = diff
                counting = False

    return max_diff

print(get_binary_gap(n))
# remember that a string is an array/ list so if you create one based on og input time complexity usually will raise to O(n) (if you currently were on O(1))
# this implementation has space complexity of O(log(n)) because when you convert an decimal int into binary the number of digits becomes log(n) + 1 (log base 2)
# then by looping over that string time complexity becomes O(log(n))