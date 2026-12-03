TREE = "#"

def row_after(forest:list[list[str]], rown:int, coln:int) -> list[str]:
    return forest[rown][coln+1:]

def col_after(forest:list[list[str]], rown:int, coln:int) -> list[str]:
    return [
        row[coln] for row in forest[rown+1:]
    ]

def offsets(treeline:list[str]) -> set[int]:
    return {
        i+1 for i, el in enumerate(treeline)
        if el == TREE
    }

def solve(source, DO_PRIMARY):
    # a square of trees is wherever on the grid we have
    # "#" == g[a][a] == g[a][a+x] == g[a+x][a] == g[a+x][a+x]
    # in this expr the bottom and rightmost rows need no check
    # fast-ish check is union of vertical and horizontal distances
    forest = [list(el.strip()) for el in source.readlines()]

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
