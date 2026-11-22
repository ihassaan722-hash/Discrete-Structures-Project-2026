import random

def randomize(edges, attempts, seed):
    random.seed(seed)
    new_edges = list(edges)
    i = random.randint(0, len(new_edges) - 1)
    print(new_edges[i])
    return new_edges

      
