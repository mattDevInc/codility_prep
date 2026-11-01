a = [100, 4, 200, 1, 3, 2]
a1 = [- 4, - 5, 4, 3, - 6]
a2 = [0, -1]

# brute force approach
def find_longest_sequence (A) :
    uniques = set(A)
    longest_sequence_len = 0
    current_sequence_len = 1
    for i in uniques :
        current_i = i
        current_sequence_len = 1
        while True :
            if current_i + 1 in uniques :
                current_sequence_len += 1
                current_i += 1
            else :
                if current_sequence_len > longest_sequence_len :
                    longest_sequence_len = current_sequence_len
                break

    return longest_sequence_len

# now in O(N), no nested loops; and account for negatives
def find_longest_sequence_optim (A) :
    if len(A) < 1 :
        return 0
    
    uniques = set(A)
    longest_sequence_len = 0
    current_sequence_len = 1
    for i in uniques:
        if i - 1 not in uniques:
            current_i = i
            current_sequence_len = 1
            while True :
                if current_i + 1 in uniques :
                    current_sequence_len += 1
                    current_i += 1
                else :
                    if current_sequence_len > longest_sequence_len :
                        longest_sequence_len = current_sequence_len
                    break

    return longest_sequence_len            




print(find_longest_sequence_optim(a2))
