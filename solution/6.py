def first_chapter(connections: dict[int, set[int]]) -> int:
    # each light has at most 4 neighbours
    # but if a light has a neighbour on the edge
    # it must be right next to the edge
    # so if we identify every edge node and march inward
    # the marchers must eventually congregate on the answer
    current = {
        node for node, others in connections.items()
        if len(others) < 4
    }
    seen = set()
    while len(current) != 1:
        seen.update(current)

        next_step = set()
        for node in current:
            next_step.update(connections[node])

        current = next_step - seen

    return list(current)[0]


def solve(source, DO_PRIMARY):
    connection_data = [el.strip() for el in source.readlines()]

    connections = {
        int(entry.split("-")[0]):
        set(map(int, entry.split("-")[1].split(",")))
        for entry in connection_data
    }
    # we see the input is not symmetrically documented
    for node1, other_nodes in connections.copy().items():
        for node2 in other_nodes:
            connections.setdefault(node2, set())
            connections[node2].add(node1)

    if DO_PRIMARY:
        return first_chapter(connections)
    return second_chapter(connections)
