
from data import R, DEPT_A, DEPT_B
from data import nodes_A, edges_A
from data import nodes_B, edges_B
from triads import count_triads
def main():

    print("NETWORK MOTIF DETECTION")
    print("Group R:", R)
    print("Department A:", DEPT_A)
    print("Department B:", DEPT_B)

    print("\nCounting triads in Department A")
    counts_A = count_triads(nodes_A, edges_A)

    print("Counting triads in Department B")
    counts_B = count_triads(nodes_B, edges_B)

    print("\nTRIAD COUNTS")
    print("Class | Dept A | Dept B")
    for i in range(13):
        print(i + 1, "    |",
              counts_A[i], "    |",
              counts_B[i])
if __name__ == "__main__":
    main()

