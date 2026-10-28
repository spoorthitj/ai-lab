
import random
import time

N = 4
MAX_RESTARTS = 100



def heuristic(state):
    conflicts = 0

    for i in range(N):
        for j in range(i + 1, N):
          
            if (state[i] == state[j] or
                    abs(state[i] - state[j]) == abs(i - j)):
                conflicts += 1

    return conflicts


def get_neighbors(state):
    neighbors = []

    for col in range(N):
        for row in range(N):
            if row != state[col]:
                neighbor = state.copy()
                neighbor[col] = row
                neighbors.append(neighbor)

    return neighbors


def print_board(state):
    print("  " + " ".join(str(i + 1) for i in range(N)))

    for row in range(N):
        line = []

        for col in range(N):
            if state[col] == row:
                line.append("Q")
            else:
                line.append(".")

        print(str(row + 1) + " " + " ".join(line))

    print()


def hill_climbing():
    total_steps = 0
    start_time = time.perf_counter()

    for restart in range(MAX_RESTARTS + 1):
        state = [random.randint(0, N - 1) for _ in range(N)]
        step = 0

        print(f"\nRestart {restart + 1}")
        print("-" * 25)

        while True:
            h = heuristic(state)
            total_steps += 1
            step += 1

            print(
                f"Step {step}:",
                [x + 1 for x in state],
                "Heuristic:", h
            )

            if h == 0:
                elapsed = time.perf_counter() - start_time

                print("\nSOLUTION FOUND!")
                print("Final state:", [x + 1 for x in state])
                print("Heuristic:", h)
                print("Restarts used:", restart)
                print("Total states examined:", total_steps)
                print(f"Execution time: {elapsed:.6f} seconds")

                print("\nFinal chessboard:")
                print_board(state)

                return state

            neighbors = get_neighbors(state)
            best_h = min(heuristic(neighbor) for neighbor in neighbors)

            # Cannot improve: restart with a random state
            if best_h >= h:
                print("Local optimum reached. Restarting...")
                break

            # Randomly choose among equally good neighbors
            best_neighbors = [
                neighbor for neighbor in neighbors
                if heuristic(neighbor) == best_h
            ]

            state = random.choice(best_neighbors)

    print("\nNo solution found within the restart limit.")
    return None



solution = hill_climbing()

if solution is not None:
    print("Final solution:", [x + 1 for x in solution])
