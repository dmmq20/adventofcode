WAYPOINTS = "roygbv"

def distance(ch, pos, track = WAYPOINTS):
    n = len(track)
    step = (track.index(ch) - pos) % n or n
    return step, (pos + step) % n

def pt1(program):
    total, pos = 0, 0
    for ch in program:
        step, pos = distance(ch, pos)
        total += step
    return total

assert pt1("roygbv") == 11
assert pt1("vbgyor") == 30
assert pt1("vvvvvv") == 35

def pt2(program):
    remaining, pos, total = set(program), 0, 0
    while remaining:
        ch = max(remaining, key=lambda c: distance(c, pos)[0])
        step, pos = distance(ch, pos)
        total += step + len(WAYPOINTS) * (program.count(ch) - 1)
        remaining.remove(ch)
    return total

assert pt2("vrvbvg") == 33
assert pt2("groovyyoyo") == 55
assert pt2("roygbvroygbvroygbv") == 103
