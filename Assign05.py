# Hill Climbing Algorithm for N-Queens Problem

import random


def get_board_size():
    while True:
        try:
            n = int(input("Enter the number of queens (N) [default is 8]: ").strip() or "8")
            if n < 1:
                print("N must be at least 1.")
            else:
                return n
        except ValueError:
            print("Please enter a valid integer.")


# Calculate conflicts between queens
def calculate_conflicts(state):
    conflicts = 0
    n = len(state)

    for i in range(n):
        for j in range(i + 1, n):

            # Same row
            if state[i] == state[j]:
                conflicts += 1

            # Same diagonal
            elif abs(state[i] - state[j]) == abs(i - j):
                conflicts += 1

    return conflicts


# Hill Climbing algorithm
def hill_climbing(n):

    while True:
        state = [random.randint(0, n - 1) for _ in range(n)]

        while True:
            current_conflicts = calculate_conflicts(state)

            if current_conflicts == 0:
                return state

            best_state = state[:]
            best_conflicts = current_conflicts

            # Generate neighbouring states
            for col in range(n):
                for row in range(n):

                    if row == state[col]:
                        continue

                    neighbour = state[:]
                    neighbour[col] = row

                    conflicts = calculate_conflicts(neighbour)

                    if conflicts < best_conflicts:
                        best_conflicts = conflicts
                        best_state = neighbour

            # Restart if no better neighbour exists
            if best_conflicts >= current_conflicts:
                break

            state = best_state


n = get_board_size()

# Solve the N-Queens problem
solution = hill_climbing(n)

print(f"\n{n}-Queens Solution:")
print("State:", solution)

print("\nNumber of Conflicts:", calculate_conflicts(solution))

print("\nChessboard:")

for row in range(n):
    for col in range(n):
        if solution[col] == row:
            print("Q", end=" ")
        else:
            print(".", end=" ")
    print()

print("\nTask Completed.")
