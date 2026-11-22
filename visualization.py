import matplotlib.pyplot as plt
from data import R, DEPT_A, DEPT_B


def plot_chart(z_A, z_B):
    classes = list(range(1, 14))
    left = []
    right = []

    for i in classes:
        left.append(i - 0.2)
        right.append(i + 0.2)

    plt.figure(figsize=(10, 5))
    plt.bar(left, z_A, width=0.4, label="Department " + str(DEPT_A))
    plt.bar(right, z_B, width=0.4, label="Department " + str(DEPT_B))
    plt.axhline(2, linestyle="--")
    plt.axhline(-2, linestyle="--")
    plt.xticks(classes)
    plt.xlabel("Triad Class")
    plt.ylabel("Z-score")
    plt.title("Network Motif Comparison R = " + str(R))
    plt.legend()
    plt.tight_layout()
    plt.savefig("motif_comparison.png")
    plt.show()
