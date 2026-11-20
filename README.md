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


## Contributions
- Sarah Shafqat (25i-0055): T1 and T2. Wrote `data.py` (loading and cleaning the data, top-20 ranking, group parameters, department subgraphs), added the dataset files)