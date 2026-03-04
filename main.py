import sys
from typing import List, Optional
from models import Package
from services import schedule_deliveries

def parse_input():
    """Reads and validates input from stdin."""
    try:
        header = sys.stdin.readline().split()
        if not header:
            return None
        
        base_cost = float(header[0])
        num_packages = int(header[1])
        
        packages: List[Package] = []
        for _ in range(num_packages):
            line = sys.stdin.readline().split()
            if not line:
                break
            pkg = Package(
                pkg_id=line[0],
                weight=float(line[1]),
                distance=float(line[2]),
                offer_code=line[3] if len(line) > 3 else None
            )
            pkg.calculate_cost(base_cost)
            packages.append(pkg)

        # Optional constraints for Problem 2
        footer = sys.stdin.readline().split()
        constraints = None
        if footer:
            constraints = {
                "num_vehicles": int(footer[0]),
                "speed": float(footer[1]),
                "max_capacity": float(footer[2])
            }
            
        return packages, constraints
    except (ValueError, IndexError) as e:
        print(f"Error parsing input: {e}", file=sys.stderr)
        return None

def main():
    data = parse_input()
    if not data:
        return

    packages, constraints = data

    if constraints:
        schedule_deliveries(
            packages, 
            constraints["num_vehicles"], 
            constraints["speed"], 
            constraints["max_capacity"]
        )

    for pkg in packages:
        print(pkg)

if __name__ == "__main__":
    main()