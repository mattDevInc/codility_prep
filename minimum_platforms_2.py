a = [900, 940, 950, 1100, 1500, 1800]
b = [910, 1200, 1120, 1130, 1900, 2000]
# sort independently, then use moving pointers
# increment i and increment platforms, also update max platforms if needed if arrivals[i] < departures[j]
# otherwise increment j and decrement platforms in use 
def solution(A, B):
    if not A or not B:
        return 0

    arrivals = sorted(A)
    departures = sorted(B)

    i = 0
    j = 0
    platforms = 0
    max_platforms = 0

    while i < len(arrivals):
        if arrivals[i] < departures[j]:
            # A train arrives
            platforms += 1
            i += 1
            max_platforms = max(max_platforms, platforms)

        else:
            # A train departs
            platforms -= 1
            j += 1

    return max_platforms