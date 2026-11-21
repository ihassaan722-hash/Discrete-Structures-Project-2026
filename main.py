
# CS1005 - Discrete Structures Project
# Integration of T1, T2, T3 and T4

# Import Sarah's departmental graphs
from data import R, DEPT_A, DEPT_B
from data import nodes_A, edges_A
from data import nodes_B, edges_B

# Import Hajra's triad counting function
from triads import count_triads


def main():

    print("NETWORK MOTIF DETECTION")
    print("=======================")

    print("Group R:", R)
    print("Department A:", DEPT_A)
    print("Department B:", DEPT_B)

    print("\nCounting triads in Department A...")
    counts_A = count_triads(nodes_A, edges_A)

    print("Counting triads in Department B...")
    counts_B = count_triads(nodes_B, edges_B)

    print("\nTRIAD COUNTS")
    print("Class | Dept A | Dept B")
    print("-----------------------")

    for i in range(13):
        print(i + 1, "    |",
              counts_A[i], "    |",
              counts_B[i])


if __name__ == "__main__":
    main()

