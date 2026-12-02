# Uniform Cost Search (UCS)

import heapq


def get_graph():
    print("Enter the weighted directed graph.")
    print("For each node, enter its neighbours and edge costs.")
    print("Enter a blank line when done adding nodes.\n")

    graph = {}

    while True:
        node = input("Enter node name (or press Enter to stop): ").strip().upper()

        if not node:
            break

        graph[node] = []
        edges_input = input(
            f"Enter edges from {node} as 'neighbour cost' pairs, comma-separated\n"
            f"  e.g.  B 2, C 5  (or press Enter for none): "
        ).strip()

        if edges_input:
            for pair in edges_input.split(","):
                parts = pair.strip().split()
                if len(parts) == 2:
                    neighbour = parts[0].upper()
                    try:
                        cost = float(parts[1])
                        graph[node].append((neighbour, cost))
                        if neighbour not in graph:
                            graph[neighbour] = []
                    except ValueError:
                        print(f"  Skipping invalid entry: {pair.strip()}")

    return graph


def get_node(graph, label):
    node = input(f"Enter the {label} node: ").strip().upper()
    if node not in graph:
        print(f"Node '{node}' not found in graph.")
        return None
    return node


def uniform_cost_search(graph, start, goal):
    priority_queue = [(0, start, [start])]
    best_cost = {start: 0}

    while priority_queue:
        cost, node, path = heapq.heappop(priority_queue)

        if cost > best_cost.get(node, float("inf")):
            continue

        print("Visiting:", node, "| Cost:", cost)

        if node == goal:
            return path, cost

        for neighbour, edge_cost in graph[node]:
            new_cost = cost + edge_cost

            if new_cost < best_cost.get(neighbour, float("inf")):
                best_cost[neighbour] = new_cost

                heapq.heappush(
                    priority_queue,
                    (new_cost, neighbour, path + [neighbour])
                )

    return None, float("inf")


graph = get_graph()

start_node = get_node(graph, "start")
goal_node = get_node(graph, "goal")

if start_node and goal_node:
    print("\nStart Node:", start_node)
    print("Goal Node:", goal_node)

    path, cost = uniform_cost_search(graph, start_node, goal_node)

    if path:
        print("\nLeast-Cost Path:")
        print(" -> ".join(path))
        print("Total Cost:", cost)
    else:
        print("No path found.")
