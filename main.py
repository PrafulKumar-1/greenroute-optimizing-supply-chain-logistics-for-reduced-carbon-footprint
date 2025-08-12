import pandas as pd
import numpy as np
from scipy.optimize import linear_sum_assignment
import matplotlib.pyplot as plt

def calculate_distance(coord1, coord2):
    """Calculates Euclidean distance between two coordinates."""
    return np.sqrt((coord1[0] - coord2[0])**2 + (coord1[1] - coord2[1])**2)

def calculate_emission(distance, vehicle_type='truck'):
    """Estimates CO2 emission based on distance and vehicle type.
    Simplified model.
    """
    if vehicle_type == 'truck':
        emission_factor = 0.2  # kg CO2 per km
    elif vehicle_type == 'train':
        emission_factor = 0.05
    else:
        emission_factor = 0.1  # Default
    return distance * emission_factor

def optimize_route(locations, demands, vehicle_capacity):
    """Optimizes route using the Hungarian algorithm (linear sum assignment).
    This is a simplified example and does not handle vehicle capacity constraints
    or multiple vehicles effectively.  A VRP solver would be needed for a real-world
    scenario.
    """
    num_locations = len(locations)
    cost_matrix = np.zeros((num_locations, num_locations))

    for i in range(num_locations):
        for j in range(num_locations):
            if i != j:
                distance = calculate_distance(locations[i], locations[j])
                emission = calculate_emission(distance)
                cost_matrix[i, j] = distance + emission  # Combine distance and emission cost
            else:
                cost_matrix[i, j] = np.inf  # Avoid assigning a location to itself

    row_ind, col_ind = linear_sum_assignment(cost_matrix)

    total_distance = cost_matrix[row_ind, col_ind].sum()

    # Construct the route
    route = [0]  # Start at the depot (location 0)
    current_location = 0
    visited = {0}

    for _ in range(num_locations - 1):
        next_location = col_ind[current_location]
        route.append(next_location)
        visited.add(next_location)
        current_location = next_location

    route.append(0) # Return to depot

    return route, total_distance

def main():
    """Main function to demonstrate the supply chain optimization."""

    # Sample logistics data (location coordinates, demand)
    locations = {
        0: (0, 0),   # Depot
        1: (1, 5),   # Customer 1
        2: (5, 1),   # Customer 2
        3: (4, 6),   # Customer 3
        4: (8, 3)    # Customer 4
    }
    demands = {1: 5, 2: 7, 3: 3, 4: 6}
    vehicle_capacity = 15

    # Convert location dictionary to list of tuples for easier indexing
    location_list = [locations[i] for i in sorted(locations.keys())]

    # Optimize the route
    route, total_cost = optimize_route(location_list, demands, vehicle_capacity)

    print("Optimized Route:", route)
    print("Total Cost (Distance + Emissions):", total_cost)

    # Visualization (basic)
    x = [locations[i][0] for i in locations]
    y = [locations[i][1] for i in locations]

    plt.figure(figsize=(8, 6))
    plt.scatter(x, y, marker='o', label='Locations')
    plt.scatter(x[0], y[0], marker='s', color='red', s=100, label='Depot')  # Mark the depot

    # Plot the route
    route_x = [locations[i][0] for i in route]
    route_y = [locations[i][1] for i in route]
    plt.plot(route_x, route_y, linestyle='-', marker='x', color='green', label='Optimized Route')

    plt.xlabel("X Coordinate")
    plt.ylabel("Y Coordinate")
    plt.title("Supply Chain Route Optimization")
    plt.legend()
    plt.grid(True)
    plt.show()

if __name__ == "__main__":
    main()