meetings = [
    (1, 3),
    (2, 5),
    (4, 7),
    (6, 9),
    (8, 10)
]
# use greedy algorithm
def max_meetings_greedy (m) :
    m.sort(key=lambda x: x[1])
    meetings_attended = 0
    last_end = 0
    for i in m :
        if i[0] >= last_end :
            meetings_attended += 1       
            last_end = i[1]
    
    return meetings_attended


max_meetings_greedy(meetings)
            

