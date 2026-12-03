TREE = "#"

def row_after(forest: list[list[str]], rown: int, coln:int) -> list[str]:
    return forest[rown][coln+1:]

def col_after(forest: list[list[str]], rown: int, coln: int) -> list[str]:
    return [
        row[coln] for row in forest[rown+1:]
    ]

def offsets(treeline: list[str]) -> set[int]:
    return {
        i+1 for i, el in enumerate(treeline)
        if el == TREE
    }

def first_chapter(forest: list[list[str]]) -> int:
    # a square of trees is wherever on the grid we have
    # "#" == g[a][a] == g[a][a+x] == g[a+x][a] == g[a+x][a+x]
    # in this expr the bottom and rightmost rows need no check
    # fast-ish check is union of vertical and horizontal distances
    squares = 0
    for rown in range(len(forest)-1):
        for coln in range(len(forest[0])-1):
            if forest[rown][coln] != TREE:
                continue

            row_hits = offsets(row_after(forest, rown, coln))
            col_hits = offsets(col_after(forest, rown, coln))

            for match in row_hits & col_hits:
                if forest[rown+match][coln+match] == TREE:
                    squares += 1

    return squares


def gather_squares(forest: list[list[str]], rown: int, coln: int) -> int:
    squares = 0
    for row_offset in range(0, len(forest) - rown):
        if row_offset > coln:
            continue
        for col_offset in range(1, len(forest[0]) - coln):
            if rown + row_offset + col_offset + 1 > len(forest):
                continue
            if (
                forest[rown + row_offset][coln + col_offset] == TREE and
                forest[rown + col_offset][coln - row_offset] == TREE and
                forest[rown + row_offset + col_offset][coln + col_offset - row_offset] == TREE
            ):
                squares += 1
    return squares

def second_chapter(forest: list[list[str]]):
    # a square is wherever for an offset O between 2 trees A and B
    # there is a tree C at a 90-degree-rotated equal-length offset O' from A
    # and a tree D at offset O from tree C
    # oaugh this is complex but i don't recall matrices so L
    squares = 0
    for rown in range(len(forest)-1):
        for coln in range(len(forest[0])-1):
            if forest[rown][coln] != TREE:
                continue

            squares += gather_squares(forest, rown, coln)

    return squares


def solve(source, DO_PRIMARY):
    forest = [list(el.strip()) for el in source.readlines()]

    if DO_PRIMARY:
        return first_chapter(forest)
    return second_chapter(forest)
