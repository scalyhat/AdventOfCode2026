from typing import Callable

# it is infeasible to store the password
# at steps needed to reach positions at 10^14.
# but ALL of the possible symbols come from the seed
# so we have to, for each of the symbols in the final password
# find the index of the corresponding seed symbol.

def calculate_endpoint(initial:int, start: int, length: int) -> tuple[int]:
    total = initial
    step = 0
    while total < start + length:
        step += 1
        total += step
    return step, total

# while writing this i realised that maybe
# it would've been better to cascade the future indices
# from each starting symbol until they go through the space
# of indices needed in the final answer
# but i shall not write that now because
# 1. am lazy and 2. it's only 1 cycle saved

def make_rollback(steps:int, total_length:int, max_index: int) -> Callable[int, int]:
    def rollback(final_index: int) -> int:
        current_index = final_index
        current_length = total_length
        step = steps
        while current_index > max_index and step > 0:
            if current_index > current_length - step - 1:
                current_index = (2*step-2) - (current_index - (current_length - step))
            current_length -= step
            step -= 1
        return current_index

    return rollback

def solve(source, DO_PRIMARY):
    seed = source.readline().strip().split(": ")[1]
    start = int(source.readline().strip().split(": ")[1])
    length = int(source.readline().strip().split(": ")[1])

    if not DO_PRIMARY:
        start += 100000000000000

    steps, final = calculate_endpoint(len(seed), start, length)
    rollback = make_rollback(steps, final, len(seed)-1)

    return "".join(
        seed[rollback(i)]
        for i in range(start-1, start+length-1)
    )
