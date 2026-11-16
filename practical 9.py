
def prim(graph, n):
    selected = [False] * n
    selected[0] = True

    total_cost = 0
    print("Edges in Minimum Spanning Tree:")

    for _ in range(n - 1):
        minimum = float('inf')
        x = 0
        y = 0

        for i in range(n):
            if selected[i]:
                for j in range(n):
                    if not selected[j] and graph[i][j] != 0:
                        if graph[i][j] < minimum:
                            minimum = graph[i][j]
                            x = i
                            y = j

        print(x, "-", y, ":", minimum)
        total_cost += minimum
        selected[y] = True

    print("Total Minimum Cost:", total_cost)


n = int(input("Enter number of vertices: "))

graph = []
print("Enter adjacency matrix:")

for i in range(n):
    row = list(map(int, input().split()))
    graph.append(row)

prim(graph, n)
