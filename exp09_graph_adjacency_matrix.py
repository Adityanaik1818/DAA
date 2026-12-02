# Experiment 9: Adjacency Matrix Representation of Directed and Undirected Graphs

def create_matrix(n, edges, directed):
    matrix = [[0] * n for _ in range(n)]
    for u, v in edges:
        matrix[u][v] = 1
        if not directed:
            matrix[v][u] = 1
    return matrix

def print_matrix(matrix):
    n = len(matrix)
    print("    " + " ".join(str(i) for i in range(n)))
    for i in range(n):
        print(f"  {i} " + " ".join(str(x) for x in matrix[i]))

def edge_present(matrix, u, v):
    return matrix[u][v] == 1

n = 5
edges = [(0, 1), (0, 3), (1, 2), (2, 3), (3, 4), (4, 1)]

# ----- Undirected graph -----
print("UNDIRECTED GRAPH")
und = create_matrix(n, edges, directed=False)
print_matrix(und)
for i in range(n):
    print(f"  Degree of node {i} = {sum(und[i])}")

# ----- Directed graph -----
print("\nDIRECTED GRAPH")
dirg = create_matrix(n, edges, directed=True)
print_matrix(dirg)
for i in range(n):
    out_deg = sum(dirg[i])
    in_deg = sum(dirg[j][i] for j in range(n))
    print(f"  Node {i}: In-degree = {in_deg}, Out-degree = {out_deg}")

# ----- Edge check -----
print("\nEDGE CHECK")
for u, v in [(3, 4), (4, 3), (0, 2)]:
    print(f"  Edge {u}->{v} in undirected graph: "
          f"{'Present' if edge_present(und, u, v) else 'Not present'}")
    print(f"  Edge {u}->{v} in directed graph  : "
          f"{'Present' if edge_present(dirg, u, v) else 'Not present'}")
```[cite: 36]
