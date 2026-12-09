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
}

SYMBOLS = TRACES.copy()
SYMBOLS["#"] = {ABOVE: False, RIGHT: False, BELOW: False, LEFT: False}
SYMBOLS["."] = {}

def invert(dir: int) -> int:
    return (dir + 2) % 4

def inquire(board: list[list[str]], x: int, y: int) -> str:
    if x < 0 or y < 0 or x >= len(board) or y >= len(board[0]):
        return "#"
    return board[x][y]

def price(board: list[list[str]], x: int, y: int) -> int:
    return COST[board[x][y]] * (1 + x + y*1000)

def find_next(board: list[list[str]], syms: set = {"."}) -> tuple[int]:
    for i, row in enumerate(board):
        for j, el in enumerate(row):
            if el in syms:
                return i,j
    return -1,-1

def single_loop(board: list[list[str]]) -> bool:
    if find_next(destroy_loop(board), set(TRACES.keys())) == (-1,-1):
        return True
    return False

def destroy_loop(board: list[list[str]]) -> list[list[str]]:
    board = [row.copy() for row in board]
    x,y = find_next(board, set(TRACES.keys()))
    while board[x][y] != "X":
        trace = board[x][y]
        board[x][y] = "X"
        for direction, ox, oy in [
            (ABOVE, -1, 0),
            (RIGHT, 0,  1),
            (BELOW, 1,  0),
            (LEFT,  0,  -1),
        ]:
            if TRACES[trace][direction] and board[x + ox][y + oy] != "X":
                x += ox
                y += oy
                break
    return board

def show_timeline(board: list[list[int]]) -> str:
    return "\n".join("".join(row) for row in board)


def suggest(board: list[list[str]], x: int, y: int) -> list[str]:
    current = {}

    for direction, neighbour in [
        (ABOVE, inquire(board, x-1, y)),
        (BELOW, inquire(board, x+1, y)),
        (LEFT,  inquire(board, x, y-1)),
        (RIGHT, inquire(board, x, y+1)),
    ]:
        if (opposite := invert(direction)) in SYMBOLS[neighbour]:
            if SYMBOLS[neighbour][opposite]:
                current[direction] = True
            else:
                current[direction] = False

    # 3 True -> guaranteed impossible
    # 2 True -> single outcome
    # 2 True/Maybe + 2 False -> single outcome
    # <=1 True + >=2 Maybe -> multiple outcomes
    options = []
    for sym, directions in TRACES.items():
        if current and all(
            current[d] == directions[d]
            for d in current
        ):
            options.append(sym)
    return options

def populate_known(board: list[list[str]]) -> list[list[str]]:
    changed = True
    while changed:
        changed = False
        for i in range(len(board)):
            for j in range(len(board[0])):
                if (current := board[i][j]) == ".":
                    proposals = suggest(board, i, j)
                    if len(proposals) == 1 and proposals[0] != current:
                        board[i][j] = proposals[0]
                        changed = True
    return board

def populate_timelines(board: list[list[str]]) -> list[list[str]]:
    timelines = [[row.copy() for row in board]]
    x, y = 0,0
    single = False
    eliminated = 0
    while not single:
        while True:
            current = timelines.pop()
            x, y = find_next(current)
            if (x,y) == (-1,-1):
                break
            proposals = suggest(current, x, y)
            if not proposals:
                eliminated += 1
            for proposal in proposals:
                new = [row.copy() for row in current]
                new[x][y] = proposal
                timelines.append(new)
        single = single_loop(current)
        if not single:
            eliminated += 1
    return current


def solve(source, DO_PRIMARY):
    board = [
        [sym for sym in row.strip()]
        for row in source.readlines()
    ]

    board = populate_known(board)

    if not DO_PRIMARY:
        board = populate_timelines(board)

    return sum(
        sum(
            price(board, i, j) for j in range(len(board[0]))
        ) for i in range(len(board))
    )
