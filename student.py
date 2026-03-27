def bfs_nodes(b, d):
    return (b**(d+1) - 1) // (b - 1)

def ids_iteration_nodes(b, i):
    return (b**(i+1) - 1) // (b - 1)

b = 2
d = 3

print("Nodes at each depth:")
for i in range(d+1):
    print(f"Depth {i}: {b**i}")

print("BFS nodes before goal:", bfs_nodes(b, d))

for i in range(d+1):
    print(f"IDS iteration {i} nodes:", ids_iteration_nodes(b, i))
