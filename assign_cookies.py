greed = [1, 2, 3]
size = [3, 2, 2]
# size input reversed returns a bug

def find_content_children (g, s) :
    cookie_freqs = {}
    g.sort(reverse=True)
    satisfied = 0
    for i in s :
        if i not in cookie_freqs :
            cookie_freqs[i] = 1
        else :
            cookie_freqs[i] += 1

    for i in g :  
        if i in cookie_freqs and cookie_freqs[i] > 0 :
            satisfied += 1
            cookie_freqs[i] -= 1
        else :
            for k in cookie_freqs :
                if i - k < 0 and cookie_freqs[k] > 0 :
                    satisfied += 1
                    cookie_freqs[k] -= 1
                    break
        print(cookie_freqs)
    return satisfied
        

print(find_content_children(greed, size))