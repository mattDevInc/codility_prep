a = [4, 2, 4, 3, 2, 4, 1]

def count_frequency (A) :
    freq = {}
    for i in A :
        if i not in freq :
            freq[i] = 1
        else :
            freq[i] += 1

    return freq

print (count_frequency(a))

def most_frequent (A) :
    frequency = count_frequency(A)
    highest_value = None
    highest_frequency = 0
    for k, v in frequency.items():
        if v > highest_frequency :
            highest_frequency = v
            highest_value = k
            

    return (highest_value, highest_frequency)

print(most_frequent(a))