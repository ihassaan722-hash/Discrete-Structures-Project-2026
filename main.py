
# R = 2901
# Pair number = 51
# Department A = 7
# Department B = 22
# Random networks = 38
# Swap attempts = 8 * edges
# Dept A attempts = 5432
# Dept B attempts = 944
# Random seed = 2901
  
from data import R, DEPT_A, DEPT_B
from data import nodes_A, edges_A
from data import nodes_B, edges_B
from triads import triadsCount
from randomize import zscores
from visualization import plot_chart

def main():
    print("NETWORK MOTIF DETECTION")
    print("Group R:", R)
    print("Department A:", DEPT_A)
    print("Department B:", DEPT_B)
    print("\nCounting triads in Department A")
    counts_A=triadsCount(nodes_A, edges_A)
    print("Counting triads in Department B")
    counts_B=triadsCount(nodes_B, edges_B)
    print("\nTraid Counts")
    print("Class | Dept A | Dept B")
    for i in range(13):
        print(i + 1, "    |",
              counts_A[i], "    |",
              counts_B[i])

    num_graphs = 20 + R % 31
    attempts_A = (5 + R % 6) * len(edges_A)
    attempts_B = (5 + R % 6) * len(edges_B)

    print("\nRandom networks:", num_graphs)
    print("Computing Z-scores for Department A")
    real_A, z_A = zscores(nodes_A, edges_A, num_graphs, attempts_A, R)
    print("Computing Z-scores for Department B")
    real_B, z_B = zscores(nodes_B, edges_B, num_graphs, attempts_B, R)

    print("\nZ-scores")
    print("Class | Z Dept A | Z Dept B")
    for i in range(13):
        print(i + 1, "    |",
              round(z_A[i], 2), "    |",
              round(z_B[i], 2))

    plot_chart(z_A, z_B)

if __name__ == "__main__":
    main()
