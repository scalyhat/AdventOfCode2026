from typing import Callable

def button_to_instruction(button: str) -> Callable[str, str]:
    instruction = button[1:-1]
    if instruction == "bksp":
        return lambda current: current[:-1] if len(current) > 1 else "0"
    elif instruction == "oct":
        return lambda current: str(oct(int(current)))[2:]
    elif instruction[0] == "*":
        mul = int(instruction[1])
        return lambda current: str(int(current) * mul)
    elif instruction[0] == "/":
        div = int(instruction[1])
        return lambda current: str(int(current) // div)
    elif instruction[1:3] == "->":
        a = instruction[0]
        b = instruction[3]
        return lambda current: current.replace(a, b)
    else:
        return lambda current: instruction if current == "0" else current + instruction

def first_chapter(buttons: list[str]):
    operations = [
        button_to_instruction(el)
        for el in buttons
    ]

    results = {"0"}
    not_analyzed = {"0"}
    depth = 3
    for _ in range(depth):
        new_results = set()
        for operation in operations:
            for existing_state in not_analyzed:
                new_results.add(operation(existing_state))
        not_analyzed = new_results.difference(results)
        results.update(new_results)

    return sum(map(int, results))


def solve(source, DO_PRIMARY):
    buttons = source.readline().strip().split(" ")

    if DO_PRIMARY:
        return first_chapter(buttons)
