COST = {
    "|":2,
    "-":3,
    "F":5,
    "7":7,
    "L":11,
    "J":13,
}

def cost(board: list[list[str]], x: int, y: int) -> int:
    return COST[board[x][y]] * (1 + x + 1000 * y)

def infer(board: list[list[str]], x: int, y: int) -> str:
    scene = [
        board[x-1][y-1:y+2],
        board[x][y-1:y+2],
        board[x+1][y-1:y+2],
    ]

    return ...


def solve(source, DO_PRIMARY):
    board = [el.strip() for el in sources.readlines()]

    board = ["#"+el+"#" for el in board]
    width = len(board[0])
    board.insert(0, ["#"]*(width))
    board.append(["#"]*(width))

    return ...
