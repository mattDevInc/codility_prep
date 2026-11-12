a = [1, 2, 3, 5, 5]
b = [3, 4, 5, 6, 7]

def solution (A, B) :
    if len(A) < 1 or len(B) < 1 :
        return 0
    
    projects = []
    for i in range(len(A)) :
        projects.append((A[i], B[i]))
    
    projects.sort(key=lambda x: x[1])
    project_end_time = 0
    projects_done = 0

    for i in projects :
        if i[0] >= project_end_time :
            project_end_time = i[1]
            projects_done += 1

    return projects_done

print(solution(a, b))  