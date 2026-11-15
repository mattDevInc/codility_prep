s = "aabaac"
cost = [1,2,3,4,1,10]
s1 = "zzzz"
cost1 = [67, 67, 67, 67]
s2 = "abc"
cost2 = [10, 5, 8]

# greedy works here
# you can also use prefix sum
def solution (s, cost) :
    cost_to_delete_char = {}
    for i in range(len(s)) :
        if s[i] not in cost_to_delete_char :
            cost_to_delete_char[s[i]] = cost[i]
        else :
            cost_to_delete_char[s[i]] += cost[i]

    minimal_cost = 0
    cost_to_delete_char = {k: v for k, v in sorted(cost_to_delete_char.items(), key=lambda item: item[1])}
    for i, k in enumerate(cost_to_delete_char) :
        if i == len(cost_to_delete_char) - 1 :
            continue
        minimal_cost += cost_to_delete_char[k]

    return minimal_cost

print(solution(s1, cost1))