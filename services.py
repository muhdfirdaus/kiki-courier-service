from typing import List, Tuple
from models import Package

def find_optimal_shipment(available_packages: List[Package], max_capacity: float) -> List[Package]:
    """
    Finds the best shipment group from a list of packages.
    Criteria (in order of priority):
    1. Maximum number of packages.
    2. Heavier total weight.
    3. Tie-breaking based on input order (implicit in recursive search).
    """
    n = len(available_packages)
    
    # Memoization could be added here for larger n, but for this scale recursion is clean.
    def solve(index: int, current_weight: float) -> Tuple[List[Package], int, float]:
        if index == n:
            return [], 0, 0.0

        # Option 1: Include current package if it fits
        best_with = ([], 0, 0.0)
        pkg = available_packages[index]
        if current_weight + pkg.weight <= max_capacity:
            pkgs, count, weight = solve(index + 1, current_weight + pkg.weight)
            best_with = ([pkg] + pkgs, count + 1, weight + pkg.weight)

        # Option 2: Exclude current package
        pkgs_without, count_without, weight_without = solve(index + 1, current_weight)
        best_without = (pkgs_without, count_without, weight_without)

        # Selection logic
        if best_with[1] > best_without[1]:
            return best_with
        elif best_without[1] > best_with[1]:
            return best_without
        else:
            # Counts are equal, pick heavier
            if best_with[2] >= best_without[2]:
                return best_with
            return best_without

    shipment, _, _ = solve(0, 0.0)
    return shipment

def schedule_deliveries(packages: List[Package], num_vehicles: int, speed: float, max_capacity: float):
    """Assigns shipments to vehicles and calculates delivery times."""
    pending = sorted(packages, key=lambda x: x.weight, reverse=True)
    vehicle_times = [0.0] * num_vehicles

    while pending:
        # 1. Group the best shipment
        shipment = find_optimal_shipment(pending, max_capacity)
        if not shipment:
            break

        # 2. Pick the first available vehicle
        v_idx = vehicle_times.index(min(vehicle_times))
        ready_time = vehicle_times[v_idx]

        # 3. Deliver
        max_dist = 0.0
        for pkg in shipment:
            pkg.set_delivery_time(ready_time + (pkg.distance / speed))
            max_dist = max(max_dist, pkg.distance)
            pending.remove(pkg)

        # 4. Vehicle returns to base
        vehicle_times[v_idx] = ready_time + 2 * (max_dist / speed)
