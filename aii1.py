import heapq

goal = (1, 2, 3,
        4, 5, 6,
        7, 8, 0)


def h(state):
    """Calculate Manhattan distance."""
    distance = 0

    for i, tile in enumerate(state):
        if tile != 0:
            goal_index = goal.index(tile)

            row, col = divmod(i, 3)
            goal_row, goal_col = divmod(goal_index, 3)

            distance += abs(row - goal_row)
            distance += abs(col - goal_col)

    return distance


def neighbors(state):
    result = []
    zero = state.index(0)
    row, col = divmod(zero, 3)

    moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    for dr, dc in moves:
        nr, nc = row + dr, col + dc

        if 0 <= nr < 3 and 0 <= nc < 3:
            new_zero = nr * 3 + nc
            new_state = list(state)

            new_state[zero], new_state[new_zero] = (
                new_state[new_zero], new_state[zero]
            )

            result.append(tuple(new_state))

    return result


def astar(start):
    # (f(n), g(n), state)
    pq = [(h(start), 0, start)]
    parent = {start: None}
    cost = {start: 0}
    expanded = set()

    print("\nInitial state:")
    print("g(n) =", 0, "h(n) =", h(start),
          "f(n) =", h(start))

    while pq:
        f, g, current = heapq.heappop(pq)

        if current in expanded:
            continue

        expanded.add(current)

        print("\nExpanding state:")
        print_state(current)
        print(f"g(n) = {g}, h(n) = {h(current)}, "
              f"f(n) = {g + h(current)}")

        if current == goal:
            path = []

            while current is not None:
                path.append(current)
                current = parent[current]

            return path[::-1]

        print("\nGenerated successors:")

        for nxt in neighbors(current):
            new_g = g + 1
            new_h = h(nxt)
            new_f = new_g + new_h

            print_state(nxt)
            print(f"g(n) = {new_g}, h(n) = {new_h}, "
                  f"f(n) = {new_f}\n")

            if nxt not in cost or new_g < cost[nxt]:
                cost[nxt] = new_g
                parent[nxt] = current
                heapq.heappush(pq, (new_f, new_g, nxt))

    return None


def print_state(state):
    for i in range(0, 9, 3):
        print(*state[i:i + 3])


def is_solvable(state):
    tiles = [x for x in state if x != 0]
    inversions = sum(
        tiles[i] > tiles[j]
        for i in range(len(tiles))
        for j in range(i + 1, len(tiles))
    )
    return inversions % 2 == 0


start = tuple(map(int, input(
    "Enter 9 numbers (use 0 for blank): "
).split()))

if len(start) != 9 or sorted(start) != list(range(9)):
    print("Invalid input!")
elif not is_solvable(start):
    print("Puzzle is not solvable.")
else:
    path = astar(start)

    if path:
        print("\nOptimal solution path:")
        for step, state in enumerate(path):
            print(f"\nStep {step}:")
            print_state(state)
            print(f"g(n) = {step}, h(n) = {h(state)}, "
                  f"f(n) = {step + h(state)}")
        print("\nTotal moves =", len(path) - 1)
    else:
        print("No solution found.")