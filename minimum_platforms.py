trains = [
    (900, 910),
    (940, 1200),
    (950, 1120),
    (1100, 1130),
    (1500, 1900),
    (1800, 2000)
]

trains2 = [
    (900, 1000),
    (900, 1000),
    (900, 1000),
    (1000, 1100)
]

def find_minimum_platforms(T):
    if not T:
        return 0

    arrivals = sorted(n[0] for n in T)
    departures = sorted(n[1] for n in T)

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

print(find_minimum_platforms(trains))