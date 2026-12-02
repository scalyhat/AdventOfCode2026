ORDER = "roygbvroygbv"
def get_distance(a:str, b:str) -> int:
    upcoming = ORDER[ORDER.index(a)+1:]
    return upcoming.index(b) + 1


def first_chapter(program:str):
    distance = 0
    current = "r"

    for p in program:
        distance += get_distance(current, p)
        current = p

    return distance


def second_chapter(program:str):
    # next furthest point is one of the same color
    selector = "rvbgyo"
    distance = 0
    current = "r"

    waypoints = {el:program.count(el) for el in set(program)}
    for p in selector:
        count = waypoints.get(p, 0)
        if not count:
            continue

        distance += get_distance(current, p)
        current = p
        distance += (count - 1)*6

    return distance


def solve(source, DO_PRIMARY):
    program = source.read().strip()

    if DO_PRIMARY:
        return first_chapter(program)

    return second_chapter(program)
