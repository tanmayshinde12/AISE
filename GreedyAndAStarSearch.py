# Greedy Best-First Search and A* Search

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
            f"  e.g.  B 1, C 2  (or press Enter for none): "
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


def get_heuristic(graph):
    print("\nEnter the heuristic value (estimated cost to goal) for each node.")
    heuristic = {}

    for node in graph:
        while True:
            try:
                h = float(input(f"  Heuristic for {node}: ").strip())
                heuristic[node] = h
                break
            except ValueError:
                print("  Please enter a valid number.")

    return heuristic


def get_node(graph, label):
    node = input(f"\nEnter the {label} node: ").strip().upper()
    if node not in graph:
        print(f"Node '{node}' not found in graph.")
        return None
    return node


# Greedy Best-First Search
def greedy_search(graph, heuristic, start, goal):
    priority_queue = [(heuristic[start], start, [start])]
    visited = set()

    while priority_queue:
        h, node, path = heapq.heappop(priority_queue)

        if node in visited:
            continue

        visited.add(node)

        if node == goal:
            return path

        for neighbour, cost in graph[node]:
            if neighbour not in visited:
                heapq.heappush(
                    priority_queue,
                    (heuristic[neighbour], neighbour, path + [neighbour])
                )

    return None


# A* Search
def a_star(graph, heuristic, start, goal):
    priority_queue = [(heuristic[start], 0, start, [start])]
    best_cost = {start: 0}

    while priority_queue:
        f, g, node, path = heapq.heappop(priority_queue)

        if g > best_cost.get(node, float("inf")):
            continue

        if node == goal:
            return path, g

        for neighbour, edge_cost in graph[node]:
            new_g = g + edge_cost

            if new_g < best_cost.get(neighbour, float("inf")):
                best_cost[neighbour] = new_g
                new_f = new_g + heuristic[neighbour]

                heapq.heappush(
                    priority_queue,
                    (new_f, new_g, neighbour, path + [neighbour])
                )

    return None, float("inf")


graph = get_graph()
heuristic = get_heuristic(graph)
start_node = get_node(graph, "start")
goal_node = get_node(graph, "goal")

if start_node and goal_node:
    print("\nStart Node:", start_node)
    print("Goal Node:", goal_node)

    greedy_path = greedy_search(graph, heuristic, start_node, goal_node)

    print("\nGreedy Best-First Search:")
    if greedy_path:
        print("Path:", " -> ".join(greedy_path))
    else:
        print("No path found.")

    a_star_path, a_star_cost = a_star(graph, heuristic, start_node, goal_node)

    print("\nA* Search:")
    if a_star_path:
        print("Path:", " -> ".join(a_star_path))
        print("Total Cost:", a_star_cost)
    else:
        print("No path found.")
