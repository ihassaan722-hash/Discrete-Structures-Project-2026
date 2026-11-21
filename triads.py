CANONICAL_CODES = [
    3, 6, 7, 10, 11, 15, 21,
    23, 25, 27, 30, 31, 63
]


# T3: Classify a triad
def triad_class(a, b, c, edges):

    # Three different vertices are required
    if a == b or a == c or b == c:
        raise ValueError("Triad vertices must be different")

    # Six possible orderings of three vertices
    orderings = [
        (a, b, c),
        (a, c, b),
        (b, a, c),
        (b, c, a),
        (c, a, b),
        (c, b, a)
    ]

    codes = []

    # Calculate a six-bit code for every ordering
    for ordering in orderings:

        x = ordering[0]
        y = ordering[1]
        z = ordering[2]

        # Exact bit order from the PDF
        possible_edges = [
            (x, y),  # bit 0
            (x, z),  # bit 1
            (y, x),  # bit 2
            (y, z),  # bit 3
            (z, x),  # bit 4
            (z, y)   # bit 5
        ]

        code = 0

        for bit in range(6):
            if possible_edges[bit] in edges:
                code = code + (2 ** bit)

        codes.append(code)

    # Minimum code across all six orderings
    canonical_code = min(codes)

    # Match the canonical code to its class
    for i in range(13):
        if canonical_code == CANONICAL_CODES[i]:
            return i + 1

    # Disconnected triads have no connected class
    return None


# T4: Count connected triads efficiently
def count_triads(nodes, edges):

    # Convert edges to a set for fast lookup
    edge_set = set(edges)

    # Create an empty neighbor set for every vertex
    neighbors = {}

    for node in nodes:
        neighbors[node] = set()

    # Treat each directed edge as an undirected
    # connection for candidate generation
    for u, v in edge_set:

        if u == v:
            continue

        neighbors[u].add(v)
        neighbors[v].add(u)

    # Store unique connected triples
    visited_triads = set()

    # Initialize all 13 counts to zero
    counts = [0] * 13

    # Every connected triad has a center
    # adjacent to the other two vertices
    for center in nodes:

        neighbor_list = sorted(neighbors[center])

        # Choose pairs of neighbors
        for i in range(len(neighbor_list)):

            for j in range(i + 1, len(neighbor_list)):

                a = center
                b = neighbor_list[i]
                c = neighbor_list[j]

                # Sort to give every triple one identity
                triple = tuple(sorted([a, b, c]))

                # Skip triples already counted
                if triple in visited_triads:
                    continue

                visited_triads.add(triple)

                # Classify using T3
                class_number = triad_class(
                    triple[0],
                    triple[1],
                    triple[2],
                    edge_set
                )

                if class_number is not None:
                    counts[class_number - 1] += 1

    return counts


# Small test graph (not the real dataset)

# Small test graph (not the real dataset)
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
