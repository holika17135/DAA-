
def find(parent, i):
    if parent[i] != i:
        parent[i] = find(parent, parent[i])
    return parent[i]


def union(parent, rank, x, y):
    root_x = find(parent, x)
    root_y = find(parent, y)

    if root_x != root_y:
        if rank[root_x] < rank[root_y]:
            parent[root_x] = root_y
        elif rank[root_x] > rank[root_y]:
            parent[root_y] = root_x
        else:
            parent[root_y] = root_x
            rank[root_x] += 1
        return True

    return False


def kruskal(edges, n):
    edges.sort(key=lambda x: x[2])

    parent = [i for i in range(n)]
    rank = [0] * n

    total_cost = 0
    count = 0

    print("Edges in Minimum Spanning Tree:")

    for u, v, weight in edges:
        if union(parent, rank, u, v):
            print(u, "-", v, ":", weight)
            total_cost += weight
            count += 1

            if count == n - 1:
                break

    if count != n - 1:
        print("Minimum Spanning Tree cannot be formed.")
    else:
        print("Total Minimum Cost:", total_cost)


n = int(input("Enter number of vertices: "))
e = int(input("Enter number of edges: "))

edges = []

print("Enter edges (source destination weight):")

for i in range(e):
    u, v, w = map(int, input().split())
    edges.append((u, v, w))

kruskal(edges, n)
