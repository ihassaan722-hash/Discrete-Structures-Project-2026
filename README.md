# Discrete-Structures-Project-2026
Finding Network Motifs in an Email Network

## Group Members
- Hassaan Imran, 25i-0165, Section B
- Sarah Shafqat, 25i-0055, Section B
- Hajra Tariq, 25i-0074, Section A
- Maryam Mir, 25i-2607, Section A

## Group Number R and Derived Parameters

R is the sum of the last 4 digits of every member's roll number:

R = 55 + 165 + 74 + 2607 = 2901

- Pair number: 2901 mod 190 = 51
- Department pair (i, j): (2, 17)
- Department A: top-20[2] = Department 7
- Department B: top-20[17] = Department 22
- Number of random networks: 20 + (2901 mod 31) = 20 + 18 = 38
- Swap multiplier: 5 + (2901 mod 6) = 5 + 3 = 8
- Swap attempts per random network: 8 × edges of the department subgraph = 5432 (Dept A), 944 (Dept B)
- Random seed: 2901

Top-20 departments ranked by number of internal edges (largest first, ties broken by smaller department ID):
```
[14, 4, 7, 21, 1, 10, 17, 0, 15, 11, 19, 13, 16, 36, 5, 9, 8, 22, 37, 20]
```

## Dataset
SNAP email-Eu-core: https://snap.stanford.edu/data/email-Eu-core.html

Files used (included in this repository):
- `email-Eu-core.txt`: directed edges (`u v` means u sent at least one email to v)
- `email-Eu-core-department-labels.txt`: department of each node

Preprocessing: self-loops and duplicate edges were removed so that the graph is simple. After cleaning, the graph has 24929 edges.

## Output of data.py (T1 and T2)

![Output of data.py](output/output.png)

## How to Run
1. Install Python 3.
2. Clone the repository: `git clone https://github.com/ihassaan722-hash/Discrete-Structures-Project-2026.git`
3. Open the repository folder. The two `.txt` dataset files must be in the same folder as `data.py`.
4. Run `python data.py` (or `py data.py` on Windows). It prints the group parameters and the size of both department subgraphs.
5. pip install matplotlib, then python main.py.


## Contributions
- Sarah Shafqat (25i-0055): T1 and T2. Wrote `data.py` (loading and cleaning the data, top-20 ranking, group parameters, department subgraphs, added the dataset files)
- Hajra Tariq (25i-0074): T3 and T4. Implemented triad classification, counted all 13 connected triad classes, and integrated the functions into main.py.
- Maryam Mir (25i-2607): T5 and T6. Wrote `randomize.py` (degree-preserving double-edge swaps with a degree check, mean, standard deviation and Z-scores for both departments) 
- Hassaan Imran (25i-0165): T7 and T8. Tested the network motif comparison chart, verified the results, uploaded the visualization and updated the document with the comparison findings.

## T3 Hand Work Example of Triad Classification

Consider a directed graph containing three vertices:
**V = {a, b, c}**
Suppose the directed edges are:
**E = {(a, b), (a, c)}**
This means vertex `a` sends an email to both `b` and `c`. There are no other directed edges between these vertices.

### Step 1 Calculate the 6 bit code
According to the required encoding, the six possible directed edges are assigned bits 0–5.

| Bit | Directed edge | Present? | Bit value |
|     |               |          |           |
| 0   |   a → b       |   Yes    | 1         |
| 1   | a → c         | Yes      | 1         |
| 2   | b → a         | No       | 0         |
| 3   | b → c         | No       | 0         |
| 4   | c → a         | No       | 0         |
| 5   | c → b         | No       | 0         |

The decimal code is:
**Code = 2⁰ + 2¹ = 1 + 2 = 3**

### Step 2 calculate the canonical code
The canonical code is the minimum decimal code obtained from all six possible orderings of the three vertices.

| Vertex ordering | Decimal code |
|           |     |
| (a, b, c) | 3   |
| (a, c, b) | 3   |
| (b, a, c) | 12  |
| (b, c, a) | 48  |
| (c, a, b) | 12  |
| (c, b, a) | 48  |

Therefore,
**Canonical code = min(3, 3, 12, 48, 12, 48) = 3**

### Step 3 identify the triad class

The assignment provides the following canonical codes for the 13 connected triad classes:

| Class | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Code | 3 | 6 | 7 | 10 | 11 | 15 | 21 | 23 | 25 | 27 | 30 | 31 | 63 |

Since canonical code **3** corresponds to **Class 1**, the result is:

**triad_class(a, b, c) = 1**

### Conclusion

The given triad belongs to "Class 1". It is connected because vertex `a` is adjacent to both `b` and `c` in the underlying undirected graph.

The classification is independent of vertex ordering because the minimum code is selected across all six permutations.
## T4 Counting Connected Triads

We counted all 13 connected triad classes in the induced subgraphs of Department A (7) and Department B (22).

The algorithm generates candidate triples by selecting pairs of neighbors of each vertex. It uses a set of sorted vertex triples to prevent duplicate counting.
Each connected triple is classified using the canonical-code method implemented in T3.
### Triad Count Results

| Triad Class | Department A (7) | Department B (22) |
| 1 | 620 | 4 |
| 2 | 105 | 4 |
| 3 | 1525 | 62 |
| 4 | 46 | 3 |
| 5 | 96 | 2 |
| 6 | 452 | 27 |
| 7 | 249 | 15 |
| 8 | 689 | 50 |
| 9 | 0 | 0 |
| 10 | 108 | 0 |
| 11 | 110 | 1 |
| 12 | 890 | 38 |
| 13 | 809 | 102 |

## T5 Randomized Networks

`randomize(edges, attempts, seed)` in `randomize.py` copies the edge list and repeats double-edge swap attempts. Two edges (a, b) and (c, d) are picked at random and replaced with (a, d) and (c, b). An attempt is rejected if a = d, c = b, or either new edge already exists. Rejected attempts still count. Each random network starts from the original department graph and uses seed R + k for network k. An assert checks that every node's in-degree and out-degree is unchanged.

## T6 Z-scores

For each class, Z = (real count - mean) / standard deviation over the 38 random networks (population standard deviation, Z = 0 if it is 0). Motif if Z > 2, anti-motif if Z < -2.

| Class | Z Dept A (7) | Z Dept B (22) |
|---|---|---|
| 1 | -5.78 | -1.42 |
| 2 | -8.27 | -1.27 |
| 3 | 1.83 | -1.22 |
| 4 | -5.44 | -0.43 |
| 5 | -7.19 | -1.51 |
| 6 | -4.07 | 1.41 |
| 7 | -3.41 | -0.91 |
| 8 | 10.36 | 2.18 |
| 9 | -5.74 | -0.48 |
| 10 | -9.09 | -2.01 |
| 11 | -0.84 | -0.69 |
| 12 | -3.47 | -1.78 |
| 13 | 7.77 | 1.52 |


## T7 Z-score Comparison Chart

Install Matplotlib with `pip install matplotlib` and run `python main.py`. The program creates `motif_comparison.png`, comparing the 13 classes for Departments 7 and 22. The chart includes dashed lines at +2 and -2, and its title contains R = 2901.
![Network Motif Comparison](motif_comparison.png)

## T8 Communication Comparison

Department 7 has Class 8 and Class 13 as motifs because their Z-scores are greater than 2. Class 8 shows one person exchanging emails in both directions with two other people, while Class 13 shows all three people emailing each other in both directions. Department 22 has only Class 8 as a motif. This suggests that Department 7 has unusually frequent two-way communication patterns, including fully connected groups of three, while Department 22 mostly shows a pattern centered on one person. Several classes are anti-motifs in Department 7, while Class 10 is an anti-motif in Department 22. We use Z-scores instead of raw counts because we are comparing each department with random graphs that preserve every person's in-degree and out-degree.
