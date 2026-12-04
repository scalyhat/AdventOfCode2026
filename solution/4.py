from math import ceil

def fit_substring(l:int, string: str) -> bool:
    buff = ["?"]*l

    for i in range(ceil(len(string)/l)):
        section = string[i*l:i*l+l]
        for j in range(len(section)):
            inspected = section[j]
            if inspected == "?":
                continue
            if buff[j] == "?":
                buff[j] = inspected
            elif inspected != buff[j]:
                return False
    return True

def iter_barcodes(barcodes: list[str]):
    instructions = 0
    for bc in barcodes:
        for l in range(1, len(bc)+1):
            if fit_substring(l, bc):
                break
        instructions += l
    return instructions


def solve(source, DO_PRIMARY):
    barcodes = [el.strip() for el in source.readlines()]

    if DO_PRIMARY:
        return iter_barcodes(barcodes)

    barcode = ["".join(barcodes)]
    return iter_barcodes(barcode)
