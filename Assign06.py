# CSP using Backtracking: Map Coloring


def get_graph():
    print("Enter the map as an adjacency list.")
    print("For each region, enter its neighbouring regions separated by spaces.")
    print("Enter a blank line when done adding regions.\n")

    graph = {}

    while True:
        region = input("Enter region name (or press Enter to stop): ").strip().upper()

        if not region:
            break

        neighbours_input = input(
            f"Enter neighbours of {region} (space-separated, or press Enter for none): "
        ).strip().upper()

        neighbours = neighbours_input.split() if neighbours_input else []
        graph[region] = neighbours

        # Ensure all neighbouring regions exist in the graph
        for neighbour in neighbours:
            if neighbour not in graph:
                graph[neighbour] = []

    return graph


def get_colors():
    colors_input = input(
        "\nEnter available colors (comma-separated) [default: Red, Green, Blue]: "
    ).strip()

    if not colors_input:
        return ["Red", "Green", "Blue"]

    colors = [c.strip().capitalize() for c in colors_input.split(",") if c.strip()]
    return colors if colors else ["Red", "Green", "Blue"]


# Store assigned colors (module-level so recursive function can access it)
color_assignment = {}


# Check whether a color is safe
def is_safe(region, color, graph):
    for neighbour in graph[region]:
        if color_assignment.get(neighbour) == color:
            return False
    return True


# Backtracking algorithm
def backtracking(regions, colors, graph):
    if len(color_assignment) == len(regions):
        return True

    for region in regions:
        if region not in color_assignment:
            break

    for color in colors:
        if is_safe(region, color, graph):
            color_assignment[region] = color

            if backtracking(regions, colors, graph):
                return True

            del color_assignment[region]

    return False


graph = get_graph()
colors = get_colors()

regions = list(graph.keys())

print("\nGraph:", graph)
print("Colors:", colors)

if backtracking(regions, colors, graph):
    print("\nMap Coloring Solution:")
    print()

    for region in regions:
        print(region, ":", color_assignment[region])

    print("\nAll constraints satisfied.")
else:
    print("\nNo solution exists with the given colors.")
