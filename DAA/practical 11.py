
INF = float('inf')

n = int(input("Enter number of vertices: "))

print("Enter adjacency matrix (use 999 for no edge):")

dist = []

for i in range(n):
    row = list(map(int, input().split()))
    for j in range(n):
        if row[j] == 999:
            row[j] = INF
    dist.append(row)

for k in range(n):
    for i in range(n):
        for j in range(n):
            dist[i][j] = min(
                dist[i][j],
                dist[i][k] + dist[k][j]
            )

print("Shortest distance matrix:")

for i in range(n):
    for j in range(n):
        if dist[i][j] == INF:
            print("INF", end=" ")
        else:
            print(int(dist[i][j]), end=" ")
    print()
