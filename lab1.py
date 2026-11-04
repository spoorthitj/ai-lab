
import random
import math

# Fix random seed to get repeatable results
random.seed(42)

# Objective function: Find minimum of f(x)
def objective(x):
    return x**2 + 10 * math.sin(x)


# Generate a neighboring solution
def get_neighbor(x):
    return x + random.uniform(-1.5, 1.5)


# Simulated Annealing Algorithm
def simulated_annealing():

    # Step 1: Initial solution
    current_x = 8.0
    current_cost = objective(current_x)

    # Store the best solution found
    best_x = current_x
    best_cost = current_cost

    # Step 2: Initialize temperature
    temperature = 100

    # Step 3: Cooling parameters
    cooling_rate = 0.95
    min_temperature = 0.1
    max_iterations = 200

    print("SIMULATED ANNEALING ALGORITHM")
    print("--------------------------------------------")
    print("Initial solution:", current_x)
    print("Initial cost:", round(current_cost, 4))
    print("--------------------------------------------")

    print("Iter | Current X | Cost | Temperature | Probability | Status")
    print("-" * 85)

    iteration = 0

    while temperature > min_temperature and iteration < max_iterations:

        iteration += 1

        # Step 4: Generate neighbor
        new_x = get_neighbor(current_x)

        # Keep solution within the search range
        new_x = max(-10, min(10, new_x))

        # Step 5: Calculate new cost
        new_cost = objective(new_x)

        # Step 6: Calculate cost difference
        delta = new_cost - current_cost

        probability = 1.0
        random_value = 0.0

        # Step 7: Decide whether to accept new solution
        if delta < 0:
            current_x = new_x
            current_cost = new_cost
            status = "Accepted (Better)"

        else:
            probability = math.exp(-delta / temperature)
            random_value = random.random()

            if random_value < probability:
                current_x = new_x
                current_cost = new_cost
                status = "Accepted (Worse)"
            else:
                status = "Rejected"

        # Step 8: Update best solution
        if current_cost < best_cost:
            best_x = current_x
            best_cost = current_cost

        # Step 9: Display iteration details
        print(
            f"{iteration:4} | "
            f"{current_x:10.4f} | "
            f"{current_cost:8.4f} | "
            f"{temperature:11.4f} | "
            f"{probability:11.4f} | "
            f"{status}"
        )

        # Step 10: Reduce temperature
        temperature = temperature * cooling_rate

    # Final result
    print("\n--------------------------------------------")
    print("FINAL RESULT")
    print("--------------------------------------------")
    print("Best X value:", round(best_x, 6))
    print("Minimum cost:", round(best_cost, 6))
    print("Total iterations:", iteration)


# Execute algorithm
simulated_annealing()
