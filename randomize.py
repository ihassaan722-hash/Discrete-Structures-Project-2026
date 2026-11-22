import random
from triads import triadsCount

def degrees(edges):
    out_deg = {}
    in_deg = {}
    for u, v in edges:
        out_deg[u] = out_deg.get(u, 0) + 1
        in_deg[v] = in_deg.get(v, 0) + 1
    return out_deg, in_deg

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

    assert degrees(edges) == degrees(new_edges)
    return new_edges

def mean(values):
    return sum(values) / len(values)

def std(values):
    m = mean(values)
    total = 0
    for v in values:
        total += (v - m) ** 2
    return (total / len(values)) ** 0.5

def zscores(nodes, edges, num_graphs, attempts, seed):
    real = triadsCount(nodes, edges)

    all_counts = []
    for k in range(num_graphs):
        random_edges = randomize(edges, attempts, seed + k)
        all_counts.append(triadsCount(nodes, random_edges))

    z = []
    for c in range(13):
        values = []
        for counts in all_counts:
            values.append(counts[c])
        sd = std(values)
        if sd == 0:
            z.append(0)
        else:
            z.append((real[c] - mean(values)) / sd)
    return real, z
