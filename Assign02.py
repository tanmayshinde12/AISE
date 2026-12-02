# BFS and DFS Graph Traversal


def get_graph():
    print("Enter the graph as adjacency list.")
    print("For each node, enter its neighbours separated by spaces.")
    print("Enter a blank line when done adding nodes.\n")

    graph = {}

    while True:
        node_input = input("Enter node name (or press Enter to stop): ").strip().upper()

        if not node_input:
            break

        neighbours_input = input(
            f"Enter neighbours of {node_input} (space-separated, or press Enter for none): "
        ).strip().upper()

        neighbours = neighbours_input.split() if neighbours_input else []
        graph[node_input] = neighbours

        # Ensure all neighbour nodes exist in the graph
        for neighbour in neighbours:
            if neighbour not in graph:
                graph[neighbour] = []

    return graph


def get_start_node(graph):
    node = input("\nEnter the starting node: ").strip().upper()
    if node not in graph:
        print(f"Node '{node}' not found in graph. Defaulting to first node.")
        node = list(graph.keys())[0]
    return node


# Breadth-First Search
def bfs(graph, start):
    visited = []
    queue = [start]

    while queue:
        node = queue.pop(0)

        if node not in visited:
            visited.append(node)
            queue.extend(graph[node])

    return visited


# Depth-First Search
def dfs(graph, start, visited=None):
    if visited is None:
        visited = []

    visited.append(start)

    for neighbour in graph[start]:
        if neighbour not in visited:
            dfs(graph, neighbour, visited)

    return visited


graph = get_graph()
start_node = get_start_node(graph)

print("\nGraph:", graph)
print("Starting Node:", start_node)

print("\nBFS Traversal:")
print(" -> ".join(bfs(graph, start_node)))

print("\nDFS Traversal:")
print(" -> ".join(dfs(graph, start_node)))
