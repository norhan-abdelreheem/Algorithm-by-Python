import numpy as np
from typing import List, Tuple, Optional
import random

class City:
    def __init__(self, id: int, x: float, y: float, open_time: float, close_time: float, service_time: float):
        self.id = id
        self.x = x
        self.y = y
        self.open_time = open_time
        self.close_time = close_time
        self.service_time = service_time

def euclidean_distance(city1: City, city2: City) -> float:
    return np.sqrt((city1.x - city2.x)**2 + (city1.y - city2.y)**2)

def calculate_arrival_time(current_time: float, travel_time: float, next_city: City) -> Tuple[float, bool]:
    """Calculate arrival time and check feasibility"""
    arrival_time = current_time + travel_time
    feasible = True
    
    # If arrive before window opens, must wait
    if arrival_time < next_city.open_time:
        arrival_time = next_city.open_time
    # If arrive after window closes, infeasible
    elif arrival_time > next_city.close_time:
        feasible = False
        
    # Add service time before going to next city
    departure_time = arrival_time + next_city.service_time
    return departure_time, feasible

def nearest_neighbor_heuristic(cities: List[City], start_city: City) -> Tuple[List[City], float, bool]:
    """Construct initial solution using nearest neighbor heuristic"""
    unvisited = cities.copy()
    unvisited.remove(start_city)
    tour = [start_city]
    total_distance = 0.0
    current_time = start_city.open_time  # Start at earliest possible time
    feasible = True
    
    while unvisited and feasible:
        last_city = tour[-1]
        nearest = None
        min_dist = float('inf')
        best_arrival = 0
        
        # Find nearest feasible city
        for city in unvisited:
            dist = euclidean_distance(last_city, city)
            departure, is_feasible = calculate_arrival_time(current_time, dist, city)
            
            if is_feasible and dist < min_dist:
                nearest = city
                min_dist = dist
                best_arrival = departure
        
        if nearest is None:
            # No feasible city found - try nearest even if violates time window
            for city in unvisited:
                dist = euclidean_distance(last_city, city)
                if dist < min_dist:
                    nearest = city
                    min_dist = dist
                    best_arrival = max(current_time + dist, city.open_time) + city.service_time
            feasible = False
        
        tour.append(nearest)
        unvisited.remove(nearest)
        total_distance += min_dist
        current_time = best_arrival
    
    # Return to start city
    dist = euclidean_distance(tour[-1], start_city)
    total_distance += dist
    departure, is_feasible = calculate_arrival_time(current_time, dist, start_city)
    if not is_feasible:
        feasible = False
    
    return tour, total_distance, feasible

def two_opt_swap(tour: List[City], i: int, k: int) -> List[City]:
    """Perform 2-opt swap between cities i and k"""
    new_tour = tour[:i] + tour[i:k+1][::-1] + tour[k+1:]
    return new_tour

def is_tour_feasible(tour: List[City]) -> Tuple[bool, float]:
    """Check if tour satisfies all time windows"""
    if not tour:
        return False, float('inf')
        
    current_time = tour[0].open_time
    total_distance = 0.0
    
    for i in range(len(tour)-1):
        from_city = tour[i]
        to_city = tour[i+1]
        
        dist = euclidean_distance(from_city, to_city)
        total_distance += dist
        
        arrival_time = current_time + dist
        # Check time window
        if arrival_time < to_city.open_time:
            arrival_time = to_city.open_time
        elif arrival_time > to_city.close_time:
            return False, total_distance
        
        current_time = arrival_time + to_city.service_time
    
    # Return to start city
    dist = euclidean_distance(tour[-1], tour[0])
    total_distance += dist
    arrival_time = current_time + dist
    if arrival_time < tour[0].open_time or arrival_time > tour[0].close_time:
        return False, total_distance
    
    return True, total_distance

def two_opt_optimization(tour: List[City], max_iterations: int = 1000) -> Tuple[List[City], float]:
    """Improve tour using 2-opt swaps"""
    if not tour:
        return [], float('inf')
        
    best_tour = tour
    feasible, best_distance = is_tour_feasible(best_tour)
    if not feasible:
        best_distance = float('inf')
    
    improved = True
    iterations = 0
    
    while improved and iterations < max_iterations:
        improved = False
        iterations += 1
        
        for i in range(1, len(tour)-2):
            for k in range(i+1, len(tour)-1):
                if k-i == 0:
                    continue
                
                new_tour = two_opt_swap(best_tour, i, k)
                feasible, new_distance = is_tour_feasible(new_tour)
                
                if feasible and new_distance < best_distance:
                    best_tour = new_tour
                    best_distance = new_distance
                    improved = True
        
    return best_tour, best_distance

def solve_tsp_tw(cities: List[City], iterations: int = 10) -> Tuple[List[City], float]:
    """Solve TSPTW using heuristic approach"""
    if not cities:
        return [], 0.0
        
    best_tour = None
    best_distance = float('inf')
    
    # Try multiple starting cities
    for _ in range(iterations):
        start_city = random.choice(cities)
        tour, distance, feasible = nearest_neighbor_heuristic(cities, start_city)
        
        if not feasible:
            # Try to repair infeasible solution
            tour, distance = two_opt_optimization(tour)
            feasible, distance = is_tour_feasible(tour)
        
        if feasible and distance < best_distance:
            best_tour = tour
            best_distance = distance
    
    # Final optimization
    if best_tour:
        best_tour, best_distance = two_opt_optimization(best_tour)
    else:
        # If no feasible solution found, return the least bad infeasible one
        start_city = random.choice(cities)
        best_tour, best_distance, _ = nearest_neighbor_heuristic(cities, start_city)
    
    return best_tour, best_distance

# Example usage with more reasonable time windows
if __name__ == "__main__":
    # Create sample cities with (id, x, y, open_time, close_time, service_time)
    # Made time windows more generous to ensure feasibility
    cities = [
        City(0, 0, 0, 0, 200, 0),       # Depot
        City(1, 10, 10, 5, 100, 1),
        City(2, 20, 20, 10, 120, 1),
        City(3, 30, 30, 15, 140, 1),
        City(4, 40, 40, 20, 160, 1)
    ]
    
    best_tour, best_distance = solve_tsp_tw(cities)
    
    if best_tour:
        print("Best tour:")
        for city in best_tour:
            print(f"City {city.id} (Window: {city.open_time}-{city.close_time})")
        print(f"Total distance: {best_distance}")
        
        # Verify feasibility
        feasible, dist = is_tour_feasible(best_tour)
        print(f"Feasible: {feasible}")
    else:
        print("No feasible tour found that satisfies all time windows")