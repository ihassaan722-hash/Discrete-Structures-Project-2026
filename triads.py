CANONICAL_CODES = [
    3, 6, 7, 10, 11, 15, 21,
    23, 25, 27, 30, 31, 63
]
def triad_class(a, b, c, edges):
    if a == b or a == c or b == c:
        raise ValueError("Triad vertices must be different")
    orderings = [
        (a, b, c),
        (a, c, b),
        (b, a, c),
        (b, c, a),
        (c, a, b),
        (c, b, a)
    ]
    codes = []
    # it will calculate the six bit code for every ordering
    for ordering in orderings:

        x = ordering[0]
        y = ordering[1]
        z = ordering[2]
        possible_edges = [
            (x, y),  # starts from bit 0
            (x, z),  
            (y, x),  
            (y, z),  
            (z, x),  
            (z, y)   # ends at bit 5
        ]
        code = 0
        for bit in range(6):
            if possible_edges[bit] in edges:
                code = code + (2 ** bit)

        codes.append(code)
    canonical_code = min(codes)
    for i in range(13):
        if canonical_code == CANONICAL_CODES[i]:
            return i + 1

    # if triads are disconnected then no connected class
    return None
def count_triads(nodes, edges):
    edge_set = set(edges)
    neighbors = {}

    for node in nodes:
        neighbors[node] = set()
    for u, v in edge_set:

        if u == v:
            continue

        neighbors[u].add(v)
        neighbors[v].add(u)
    visited_triads = set()
    counts = [0] * 13

    for center in nodes:
        neighbor_list = sorted(neighbors[center])
        for i in range(len(neighbor_list)):
            for j in range(i + 1, len(neighbor_list)):
                a = center
                b = neighbor_list[i]
                c = neighbor_list[j]
                triple = tuple(sorted([a, b, c]))
                if triple in visited_triads:
                    continue
                visited_triads.add(triple)
                class_number = triad_class(
                    triple[0],
                    triple[1],
                    triple[2],
                    edge_set
                )
                if class_number is not None:
                    counts[class_number - 1] += 1
    return counts
if __name__ == "__main__":

    test_nodes = {1, 2, 3}
    test_edges = {
        (1, 2),
        (2, 1),
        (1, 3),
        (3, 1),
        (2, 3),
        (3, 2)
    }
    print("T3 Test:")
    print("Triad class:",
          triad_class(1, 2, 3, test_edges))

    print("\nT4 Test:")
    result = count_triads(test_nodes, test_edges)

    for i in range(13):
        print("Class", i + 1, ":", result[i])
