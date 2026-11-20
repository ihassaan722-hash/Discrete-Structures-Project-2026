# Group number R = 55 + 165 + 74 + 2607 = 2901
# Pair number    = R mod 190 = 51  -> (2, 17)
# Random graphs  = 20 + (R mod 31) = 38
# Swap attempts  = (5 + (R mod 6)) * edges = 8 * edges
# Seed           = R = 2901

EDGES_FILE = "email-Eu-core.txt"
DEPT_FILE = "email-Eu-core-department-labels.txt"

ROLL_LAST4 = [55, 165, 74, 2607]
R = sum(ROLL_LAST4)


def load_edges(filename):
    unique_edges = set()
    file = open(filename, "r")
    for line in file:
        parts = line.split()
        if len(parts) != 2:
            continue
        u = int(parts[0])
        v = int(parts[1])
        if u == v:
            continue
        unique_edges.add((u, v))
    file.close()
    return sorted(unique_edges)


def load_departments(filename):
    dept_of = {}
    file = open(filename, "r")
    for line in file:
        parts = line.split()
        if len(parts) != 2:
            continue
        node = int(parts[0])
        dept = int(parts[1])
        dept_of[node] = dept
    file.close()
    return dept_of


def count_internal_edges(edges, dept_of):
    counts = {}
    for dept in dept_of.values():
        counts[dept] = 0
    for (u, v) in edges:
        if u in dept_of and v in dept_of:
            if dept_of[u] == dept_of[v]:
                counts[dept_of[u]] += 1
    return counts


def get_top20(counts):
    ranking = []
    for dept in counts:
        ranking.append((-counts[dept], dept))
    ranking.sort()
    top20 = []
    for i in range(20):
        top20.append(ranking[i][1])
    return top20


def get_pair(number):
    pairs = []
    for i in range(20):
        for j in range(i + 1, 20):
            pairs.append((i, j))
    return pairs[number]


def get_subgraph(dept, edges, dept_of):
    nodes = []
    for node in dept_of:
        if dept_of[node] == dept:
            nodes.append(node)
    nodes.sort()
    node_set = set(nodes)
    sub_edges = []
    for (u, v) in edges:
        if u in node_set and v in node_set:
            sub_edges.append((u, v))
    return nodes, sub_edges


# T1: 
edges = load_edges(EDGES_FILE)
dept_of = load_departments(DEPT_FILE)
internal_counts = count_internal_edges(edges, dept_of)
top20 = get_top20(internal_counts)

PAIR_NUMBER = R % 190
I, J = get_pair(PAIR_NUMBER)
DEPT_A = top20[I]
DEPT_B = top20[J]
NUM_RANDOM = 20 + (R % 31)
SWAP_MULTIPLIER = 5 + (R % 6)
SEED = R

# T2:
nodes_A, edges_A = get_subgraph(DEPT_A, edges, dept_of)
nodes_B, edges_B = get_subgraph(DEPT_B, edges, dept_of)

SWAP_ATTEMPTS_A = SWAP_MULTIPLIER * len(edges_A)
SWAP_ATTEMPTS_B = SWAP_MULTIPLIER * len(edges_B)


if __name__ == "__main__":
    print("R =", R)
    print("Edges after cleaning:", len(edges))
    print("Top-20 departments:", top20)
    print("Pair number:", PAIR_NUMBER, "->", (I, J))
    print("Department A:", DEPT_A, "(top-20 index", I, ")")
    print("Department B:", DEPT_B, "(top-20 index", J, ")")
    print("Random networks:", NUM_RANDOM)
    print("Swap multiplier:", SWAP_MULTIPLIER)
    print("Seed:", SEED)
    print("Dept A: nodes =", len(nodes_A), "edges =", len(edges_A),
          "swap attempts =", SWAP_ATTEMPTS_A)
    print("Dept B: nodes =", len(nodes_B), "edges =", len(edges_B),
          "swap attempts =", SWAP_ATTEMPTS_B)