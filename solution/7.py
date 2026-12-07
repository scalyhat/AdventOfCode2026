def as_coords(s: str) -> tuple[int]:
    return tuple(map(int, s.split(",")))

def dependency_line(instructions: dict[str, str], address: str) -> list[str]:
    instruction = instructions[address]
    if "at" in instruction:
        return []
    elif "from" in instruction:
        prerequisite = instruction.split("from ")[1]
        return [*dependency_line(instructions, prerequisite), address]
    elif "between" in instruction:
        prerequisites = instruction.split("between ")[1].split(" and ")
        return [
            *dependency_line(instructions, prerequisites[0]),
            *dependency_line(instructions, prerequisites[1]),
            address
        ]


def solve(source, DO_PRIMARY):
    instructions = {
        el.strip().split(" is ")[0]:el.strip().split(" is ")[1]
        for el in source.readlines()
    }

    resolve = dependency_line(instructions, "SHOVEL")

    locations = {
        k: (
            as_coords(v[3:])
            if "at" in v else None
        ) for k, v in instructions.items()
    }

    for point in resolve:
        instruction = instructions[point]
        if "from" in instruction:
            raw, origin_name = instruction.split(" from ")
            origin = locations[origin_name]
            offset = as_coords(raw)
            locations[point] = (
                origin[0] + offset[0],
                origin[1] + offset[1],
            )
        elif "between" in instruction:
            first_name, second_name = instruction[8:].split(" and ")
            first = locations[first_name]
            second = locations[second_name]
            locations[point] = (
                (first[0] + second[0]) // 2,
                (first[1] + second[1]) // 2,
            )

    return locations["SHOVEL"]
