def create_address_book(connections: dict[int, set[int]]) -> dict[int, tuple[int]]:
    # marching from edges directly is fast
    # but makes it nontrivial to understand the orientation
    # we must first establish tentative edge layouts
    # and then march from the next layer onward

    # there's a center so we are guaranteed a n*2+1 square
    side = len(connections) ** 0.5

    def neighbours(coords: tuple[int]) -> set[tuple[int]]:
        nonlocal side
        opts = set()
        if coords[0] > 0:
            opts.add((coords[0] -1, coords[1]))
        if coords[1] > 0:
            opts.add((coords[0], coords[1] -1))
        if coords[0] < side-1:
            opts.add((coords[0] +1, coords[1]))
        if coords[1] < side-1:
            opts.add((coords[0], coords[1] +1))
        return opts

    addresses = {}

    # and before we establish the full edge
    # we need one corner as an anchor for the orientation
    vertices = [
        node for node, others in connections.items()
        if len(others) == 2
    ]
    # pick a starting rotation
    anchor = vertices.pop(0)
    addresses[anchor] = (0,0)
    # pick a starting mirroring
    orienteers = list(connections[anchor])
    addresses[orienteers[0]] = (0,1)
    addresses[orienteers[1]] = (1,0)

    current = set(orienteers)
    seen = current.copy() | {anchor}
    while len(addresses) < 4*side-4:
        seen.update(current)
        next_step = set()
        for node in current:
            addition = [
                con for con in connections[node]
                if len(connections[con]) < 4
                and con not in seen
            ]
            if not addition:
                continue
            addition = addition[0]
            next_step.add(addition)

            address_options = [
                opt for opt in neighbours(addresses[node])
                if opt not in addresses.values()
                and len(neighbours(opt)) < 4
            ]
            if not address_options:
                continue
            addresses[addition] = address_options[0]
        current = next_step - seen

    current = {
        node for node, others in connections.items()
        if len(others) == 3
    }
    while len(addresses) != len(connections):
        seen.update(current)
        next_step = set()
        for node in current:
            addition = [
                con for con in connections[node]
                if con not in seen
            ]
            if not addition:
                continue
            addition = addition[0]
            next_step.add(addition)

            address_options = [
                opt for opt in neighbours(addresses[node])
                if opt not in addresses.values()
            ]
            if not address_options:
                continue
            addresses[addition] = address_options[0]
        current = next_step - seen
    return addresses

def first_chapter(connections: dict[int, set[int]]) -> int:
    # each light has at most 4 neighbours
    # but if a light has a neighbour on the edge
    # it must be right next to the edge
    # so if we identify every edge node and march inward
    # the marchers must eventually congregate on the answer
    addresses = create_address_book(connections)

    side = len(connections) ** 0.5
    for node, address in addresses.items():
        if address == (side // 2, side // 2):
            return node

def second_chapter(connections: dict[int, set[int]]) -> tuple(int,int):
    # suppose we should actually have the marchers
    # construct a map for us to consult later
    addresses = create_address_book(connections)

    # no separate input for coord pins
    # 1 -> 47,30; 2 -> 29,59; 3 -> 56,35
    # and the field does not start at 0,0
    # so offsets 1 -18,+29 -> 2 and 1 +9,+5 -> 3
    offset_1 = (
        addresses[2][0] - addresses[1][0],
        addresses[2][1] - addresses[1][1],
    )
    offset_2 = (
        addresses[3][0] - addresses[1][0],
        addresses[3][1] - addresses[1][1],
    )
    # we rotate and mirror these offsets until they match
    for translation in (
        lambda point: (point[0], point[1]),
        lambda point: (point[1], point[0]),

        lambda point: (-point[0], point[1]),
        lambda point: (-point[1], point[0]),

        lambda point: (point[0], -point[1]),
        lambda point: (point[1], -point[0]),

        lambda point: (-point[0], -point[1]),
        lambda point: (-point[1], -point[0]),
    ):
        if (
            translation(offset_1) == (-18, 29) and
            translation(offset_2) == (9, 5)
        ):
            break

    true_2026_offset = translation((
        addresses[2026][0] - addresses[1][0],
        addresses[2026][1] - addresses[1][1],
    ))

    return (
        true_2026_offset[0] + 47,
        true_2026_offset[1] + 30
    )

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
