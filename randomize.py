import random

def randomize(edges, attempts, seed):
    random.seed(seed)
    new_edges = list(edges)
    edge_set = set(new_edges)

    for _ in range(attempts):
        i = random.randint(0, len(new_edges) - 1)
        j = random.randint(0, len(new_edges) - 1)
        a, b = new_edges[i]
        c, d = new_edges[j]

        if a == d or c == b:
            continue
        if (a, d) in edge_set or (c, b) in edge_set:
            continue

        edge_set.remove((a, b))
        edge_set.remove((c, d))
        edge_set.add((a, d))
        edge_set.add((c, b))
        new_edges[i] = (a, d)
        new_edges[j] = (c, b)

    return new_edges

print(randomize([(1, 2), (3, 4), (5, 6), (7, 8)], 10, 7))
