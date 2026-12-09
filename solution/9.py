ABOVE = 0
RIGHT = 1
BELOW = 2
LEFT  = 3
DIRECTIONS = [
    ABOVE,
    RIGHT,
    BELOW,
    LEFT
]

COST = {
    "|":2,
    "-":3,
    "F":5,
    "7":7,
    "L":11,
    "J":13,
    "#":0,
    ".":0
}

TRACES = {
    "|": {ABOVE: True,  RIGHT: False, BELOW: True,  LEFT: False},
    "-": {ABOVE: False, RIGHT: True,  BELOW: False, LEFT: True},
    "F": {ABOVE: False, RIGHT: True,  BELOW: True,  LEFT: False},
    "7": {ABOVE: False, RIGHT: False, BELOW: True,  LEFT: True},
    "L": {ABOVE: True,  RIGHT: True,  BELOW: False, LEFT: False},
    "J": {ABOVE: True,  RIGHT: False, BELOW: False, LEFT: True},
    "#": {ABOVE: False, RIGHT: False, BELOW: False, LEFT: False},
    ".": {},
}

def invert(dir: int) -> int:
    return (dir + 2) % 4

def inquire(board: list[list[str]], x: int, y: int) -> str:
    if x < 0 or y < 0 or x >= len(board) or y >= len(board[0]):
        return "#"
    return board[x][y]

def price(board: list[list[str]], x: int, y: int) -> int:
    return COST[board[x][y]] * (1 + x + y*1000)


def infer(board: list[list[str]], x: int, y: int) -> str:
    yay = 0
    nay = 0
    current = {}

    for direction, neighbour in [
        (ABOVE, inquire(board, x-1, y)),
        (BELOW, inquire(board, x+1, y)),
        (LEFT,  inquire(board, x, y-1)),
        (RIGHT, inquire(board, x, y+1)),
    ]:
        if (opposite := invert(direction)) in TRACES[neighbour]:
            if TRACES[neighbour][opposite]:
                current[direction] = True
                yay += 1
            else:
                current[direction] = False
                nay += 1

    # 3 True -> guaranteed impossible
    # 2 True -> known
    # 2 True/Maybe + 2 False -> known
    # <=1 True + >=2 Maybe -> unknown
    if yay == 2 or nay == 2:
        found = set(current.keys())
        for sym, directions in TRACES.items():
            if all(
                current[d] == directions[d]
                for d in found
            ):
                return sym

    # soft inference
    return "."

def populate(board: list[list[str]]) -> list[list[str]]:
    changed = True
    while changed:
        changed = False
        for i in range(len(board)):
            for j in range(len(board[0])):
                if (current := board[i][j]) == ".":
                    if (proposed := infer(board, i, j)) != current:
                        board[i][j] = proposed
                        changed = True
    return board


def solve(source, DO_PRIMARY):
    board = [
        [sym for sym in row.strip()]
        for row in source.readlines()
    ]

    board = populate(board)

    return sum(
        sum(
            price(board, i, j) for j in range(len(board[0]))
        ) for i in range(len(board))
    )
