# Experiment 8: Minimum Cost Spanning Tree (Kruskal's and Prim's Algorithms)

# ---------- Kruskal's algorithm using Disjoint Set Union ----------
def find(parent, i):
    if parent[i] != i:
        parent[i] = find(parent, parent[i])
    return parent[i]

def union(parent, rank, x, y):
    rx, ry = find(parent, x), find(parent, y)
    if rank[rx] < rank[ry]:
        parent[rx] = ry
    elif rank[rx] > rank[ry]:
        parent[ry] = rx
    else:
        parent[ry] = rx
        rank[rx] += 1

def kruskal(n, edges):
    edges = sorted(edges, key=lambda e: e[2])
    parent = list(range(n))
    rank = [0] * n
    mst, cost = [], 0
    for u, v, w in edges:
        if find(parent, u) != find(parent, v):
            union(parent, rank, u, v)
            mst.append((u, v, w))
            cost += w
    return mst, cost

# ---------- Prim's algorithm using adjacency matrix ----------
def prim(graph):
    n = len(graph)
    INF = float('inf')
    key = [INF] * n
    parent = [-1] * n
    in_mst = [False] * n
    key[0] = 0
    for _ in range(n):
        u = min((k, i) for i, k in enumerate(key) if not in_mst[i])[1]
        in_mst[u] = True
        for v in range(n):
            if graph[u][v] and not in_mst[v] and graph[u][v] < key[v]:
                key[v] = graph[u][v]
                parent[v] = u
    mst = [(parent[v], v, graph[parent[v]][v]) for v in range(1, n)]
    return mst, sum(w for _, _, w in mst)

n = 6
edges = [(0, 1, 4), (0, 2, 3), (1, 2, 5), (1, 3, 9),
         (2, 3, 7), (2, 4, 8), (3, 4, 2), (3, 5, 6), (4, 5, 10)]
graph = [[0] * n for _ in range(n)]
for u, v, w in edges:
    graph[u][v] = graph[v][u] = w

print("Edges (u, v, weight):", edges)
mst, cost = kruskal(n, edges)
print("\nKruskal's MST edges:")
for u, v, w in mst:
    print(f"  {u} - {v} : {w}")
print("Total cost =", cost)

mst, cost = prim(graph)
print("\nPrim's MST edges:")
for u, v, w in mst:
    print(f"  {u} - {v} : {w}")
print("Total cost =", cost)
