
import heapq
from itertools import count
from time import perf_counter


GOAL = (1, 2, 3,
        4, 5, 6,
        7, 8, 0)


def manhattan_distance(state):
    """Calculate Manhattan distance from the goal."""

    distance = 0

    for i, tile in enumerate(state):
        if tile == 0:
            continue

        row, col = divmod(i, 3)
        goal_row, goal_col = divmod(tile - 1, 3)

        distance += abs(row - goal_row) + abs(col - goal_col)

    return distance


def get_neighbors(state):
    """Generate valid neighboring states and blank movements."""

    blank = state.index(0)
    row, col = divmod(blank, 3)

    moves = [
        (-1, 0, "Up"),
        (1, 0, "Down"),
        (0, -1, "Left"),
        (0, 1, "Right")
    ]

    neighbors = []

    for dr, dc, direction in moves:
        new_row = row + dr
        new_col = col + dc

        if 0 <= new_row < 3 and 0 <= new_col < 3:
            new_blank = new_row * 3 + new_col

            new_state = list(state)
            new_state[blank], new_state[new_blank] = (
                new_state[new_blank],
                new_state[blank]
            )

            neighbors.append((tuple(new_state), direction))

    return neighbors


def is_solvable(state):
    """Check solvability for the standard 3x3 goal."""

    tiles = [tile for tile in state if tile != 0]
    inversions = 0

    for i in range(len(tiles)):
        for j in range(i + 1, len(tiles)):
            if tiles[i] > tiles[j]:
                inversions += 1

    return inversions % 2 == 0


def a_star(initial):
    """Solve the puzzle using A* search."""

    start_time = perf_counter()

    counter = count()
    open_list = []

    
    heapq.heappush(
        open_list,
        (manhattan_distance(initial), next(counter), 0, initial)
    )

    parent = {initial: (None, None)}
    best_g = {initial: 0}

    explored = 0
    generated = 0

    while open_list:
        f, _, g, current = heapq.heappop(open_list)

       
        if g != best_g.get(current):
            continue

        explored += 1

        if current == GOAL:
            path = []
            moves = []
            state = current

            while state is not None:
                previous, direction = parent[state]
                path.append(state)

                if direction is not None:
                    moves.append(direction)

                state = previous

            path.reverse()
            moves.reverse()

            elapsed = perf_counter() - start_time

            return path, moves, explored, generated, elapsed

        for neighbor, direction in get_neighbors(current):
            new_g = g + 1

            if new_g < best_g.get(neighbor, float("inf")):
                best_g[neighbor] = new_g
                parent[neighbor] = (current, direction)

                h = manhattan_distance(neighbor)
                new_f = new_g + h

                heapq.heappush(
                    open_list,
                    (new_f, next(counter), new_g, neighbor)
                )

                generated += 1

    elapsed = perf_counter() - start_time
    return None, None, explored, generated, elapsed


def print_board(state):
    """Display the puzzle in a readable format."""

    print("+---+---+---+")

    for i in range(0, 9, 3):
        row = state[i:i + 3]
        print("|", end=" ")

        for tile in row:
            value = "_" if tile == 0 else str(tile)
            print(value, "|", end=" ")

        print()
        print("+---+---+---+")


def get_initial_state():
    """Read and validate user input."""

    while True:
        print("\nEnter the 9 tiles separated by spaces.")
        print("Use 0 for the blank tile.")
        print("Example: 1 2 3 4 5 6 7 0 8")

        try:
            values = list(map(int, input("\nYour puzzle: ").split()))

            if len(values) != 9:
                print("Error: Enter exactly 9 numbers.")
                continue

            if sorted(values) != list(range(9)):
                print("Error: Use every number from 0 to 8 exactly once.")
                continue

            return tuple(values)

        except ValueError:
            print("Error: Enter integers separated by spaces.")


def main():
    print("=" * 35)
    print("       A* 8-PUZZLE SOLVER")
    print("=" * 35)

    print("\nGoal state:")
    print_board(GOAL)

    initial = get_initial_state()

    print("\nInitial state:")
    print_board(initial)

    if not is_solvable(initial):
        print("\nThis puzzle is NOT solvable.")
        print("Try another initial configuration.")
        return

    print("\nSearching for the shortest solution...")

    path, moves, explored, generated, elapsed = a_star(initial)

    if path is None:
        print("No solution found.")
        return

    print("\n" + "=" * 35)
    print("          SOLUTION FOUND")
    print("=" * 35)

    print("Minimum moves:", len(moves))
    print("States explored:", explored)
    print("States generated:", generated)
    print(f"Execution time: {elapsed:.6f} seconds")

    print("\nSolution steps:")

    for i, state in enumerate(path):
        if i == 0:
            print("\nStep 0: Initial state")
        else:
            print(f"\nStep {i}: Blank moves {moves[i - 1]}")

        print_board(state)

    print("Puzzle solved successfully!")


if __name__ == "__main__":
    main()
