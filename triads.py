
CanonicalCode= [
    3, 6, 7, 10, 11, 15, 21,
    23, 25, 27, 30, 31, 63
]
currentEdges=set()
def triadClass(a, b, c):
    if a==b or a==c or b==c:
        raise ValueError("Triad vertices must be different")
    orderings = [
        (a, b, c),
        (a, c, b),
        (b, a, c),
        (b, c, a),
        (c, a, b),
        (c, b, a)
    ]
    codes=[]
    for ordering in orderings:
        x=ordering[0]
        y=ordering[1]
        z=ordering[2]
        possibleEdges= [
            (x, y),  # bit 0
            (x, z), 
            (y, x),  
            (y, z),  
            (z, x),  
            (z, y)   # bit 5
        ]
        code=0
        for bit in range(6):
            if possibleEdges[bit] in currentEdges:
                code= code+(2 ** bit)
        codes.append(code)
    canonical_code = min(codes)
    for i in range(13):
        if canonical_code==CanonicalCode[i]:
            return i + 1
    return None
def triadsCount(nodes, edges):
    global currentEdges
    currentEdges = set(edges)
    neighbors = {}
    for node in nodes:
        neighbors[node] = set()
    for u, v in currentEdges:
        if u == v:
            continue
        neighbors[u].add(v)
        neighbors[v].add(u)
    visitedTriads = set()
    counts=[0] * 13
    for center in nodes:
        neighborList = sorted(neighbors[center])
        for i in range(len(neighborList)):
            for j in range(i + 1, len(neighborList)):
                a=center
                b=neighborList[i]
                c=neighborList[j]
                triple = tuple(sorted([a, b, c]))
                if triple in visitedTriads:
                    continue
                visitedTriads.add(triple)
                classNum=triadClass(
                    triple[0],
                    triple[1],
                    triple[2]
                )
                if classNum is not None:
                    counts[classNum-1] +=1
    return counts
if __name__ == "__main__":
    testNodes= {1, 2, 3}
    testEdges= {
        (1, 2),
        (2, 1),
        (1, 3),
        (3, 1),
        (2, 3),
        (3, 2)
    }
    print("T4 test:")
    result=triadsCount(testNodes,testEdges)
    print("T3 test:")
    print("Triad class:", triadClass(1,2,3))
    for i in range(13):
        print("Class", i + 1, ":", result[i])
