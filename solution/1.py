def solve(source, DO_PRIMARY):
    data = [int(el.strip()) for el in source.readlines()]

    counts = {}
    for el in data:
        counts[el] = (counts.get(el, None) or 0) + 1

    ranks = {}
    for k,v in counts.items():
        ranks.setdefault(v, [])
        ranks[v].append(k)

    tops = sorted(ranks.keys(), reverse = DO_PRIMARY)
    parts = []
    while len(parts) < 3:
        parts.extend(ranks[tops.pop(0)])

    return parts[0] * parts[1] * parts[2]
