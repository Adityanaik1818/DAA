# Experiment 7: Traveling Salesperson Problem using Dynamic Programming
# (Held-Karp algorithm with bitmasking)

INF = float('inf')

def tsp(dist):
    n = len(dist)
    # dp[mask][i] = min cost to start at 0, visit set 'mask', end at i
    dp = [[INF] * n for _ in range(1 << n)]
    parent = [[-1] * n for _ in range(1 << n)]
    dp[1][0] = 0
    for mask in range(1 << n):
        for i in range(n):
            if dp[mask][i] == INF or not (mask & (1 << i)):
                continue
            for j in range(n):
                if mask & (1 << j):
                    continue
                new_mask = mask | (1 << j)
                cost = dp[mask][i] + dist[i][j]
                if cost < dp[new_mask][j]:
                    dp[new_mask][j] = cost
                    parent[new_mask][j] = i
    full = (1 << n) - 1
    best, last = INF, -1
    for i in range(1, n):
        cost = dp[full][i] + dist[i][0]
        if cost < best:
            best, last = cost, i
    # Reconstruct the tour
    path, mask = [], full
    while last != -1:
        path.append(last)
        prev = parent[mask][last]
        mask ^= (1 << last)
        last = prev
    path.reverse()
    path.append(0)
    return best, path

dist = [[0, 12, 29, 22, 13],
        [12, 0, 19, 3, 25],
        [29, 19, 0, 21, 16],
        [22, 3, 21, 0, 17],
        [13, 25, 16, 17, 0]]

print("Distance matrix:")
for row in dist:
    print(" ", row)
cost, tour = tsp(dist)
print("Optimal tour:", " -> ".join(str(c + 1) for c in tour))
print("Minimum tour cost =", cost)
