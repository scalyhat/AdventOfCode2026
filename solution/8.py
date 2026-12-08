def generate_fit(seed: str, minimum_length: int) -> str:
    password = seed
    step = 0
    while len(password) < minimum_length:
        step += 1
        password += password[step-1:2*step-1][::-1]
    return password

def solve(source, DO_PRIMARY):
    seed = source.readline().strip().split(": ")[1]
    start = int(source.readline().strip().split(": ")[1])
    length = int(source.readline().strip().split(": ")[1])

    return generate_fit(seed, start + length)[start-1:start+length-1]
