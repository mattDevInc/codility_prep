a = [100, 4, 200, 1, 3, 2]
a1 = [0, 3, 7, 2, 5, 8, 4, 6, 0, 1]

# apparently this is O(N) time because the inner loop only does a part of N
def solution (A) :
    available_nums = set(A)
    longest_consecutive_seq = 0
    current_sequence = 0
    sequencing = True

    for i in A :
        if (i - 1) not in available_nums :
            index = i
            current_sequence = 0
            while sequencing :
                if index in available_nums :
                    current_sequence += 1 
                else :
                    sequencing = False
                    longest_consecutive_seq = max(longest_consecutive_seq, current_sequence)
                index += 1
        
        sequencing = True

    return longest_consecutive_seq

print(solution(a))

    
