
from itertools import permutations

n = int(input("Enter number of cities: "))

print("Enter cost matrix:")

cost = []

for i in range(n):
    row = list(map(int, input().split()))
    cost.append(row)

cities = list(range(1, n))

min_cost = float('inf')
best_path = None

for path in permutations(cities):
    current_path = (0,) + path + (0,)
    total_cost = 0

    for i in range(n):
        total_cost += cost[current_path[i]][current_path[i + 1]]

    if total_cost < min_cost:
        min_cost = total_cost
        best_path = current_path

print("Minimum Cost:", min_cost)

print("Optimal Tour:", end=" ")

for city in best_path:
    print(city, end=" ")

print()
