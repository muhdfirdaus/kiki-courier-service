import math
from dataclasses import dataclass, field
from typing import Optional, Dict

@dataclass(frozen=True)
class Offer:
    """Represents a discount offer with specific eligibility criteria."""
    code: str
    discount_pct: float
    min_dist: float
    max_dist: float
    min_weight: float
    max_weight: float

    def is_eligible(self, distance: float, weight: float) -> bool:
        """Determines if a package qualifies for the offer."""
        return (self.min_dist <= distance <= self.max_dist and 
                self.min_weight <= weight <= self.max_weight)

# Centralized offer repository - in a larger app, this would be in a DB or config file
OFFERS: Dict[str, Offer] = {
    "OFR001": Offer("OFR001", 10.0, 0, 199, 70, 200),
    "OFR002": Offer("OFR002", 7.0, 50, 150, 100, 250),
    "OFR003": Offer("OFR003", 5.0, 50, 250, 10, 150)
}

class Package:
    """Domain model representing a package to be delivered."""
    
    BASE_WEIGHT_COST = 10
    BASE_DISTANCE_COST = 5

    def __init__(self, pkg_id: str, weight: float, distance: float, offer_code: Optional[str] = None):
        if weight <= 0:
            raise ValueError(f"Package {pkg_id} must have a positive weight.")
        if distance <= 0:
            raise ValueError(f"Package {pkg_id} must have a positive distance.")

        self.id = pkg_id
        self.weight = weight
        self.distance = distance
        self.offer_code = offer_code
        
        # Computed attributes
        self.discount_amount = 0.0
        self.total_cost = 0.0
        self.delivery_time: Optional[float] = None

    def calculate_cost(self, base_delivery_cost: float):
        """Calculates delivery cost and applies applicable offers."""
        gross_cost = base_delivery_cost + (self.weight * self.BASE_WEIGHT_COST) + (self.distance * self.BASE_DISTANCE_COST)
        
        offer = OFFERS.get(self.offer_code)
        if offer and offer.is_eligible(self.distance, self.weight):
            self.discount_amount = (offer.discount_pct / 100.0) * gross_cost
        else:
            self.discount_amount = 0.0
            
        self.total_cost = gross_cost - self.discount_amount

    def set_delivery_time(self, time: float):
        """Sets the estimated delivery time, rounding down to 2 decimal places."""
        # Using a small epsilon to avoid floating point 'near-miss' issues during truncation
        self.delivery_time = math.floor(time * 100 + 1e-9) / 100.0

    def __str__(self) -> str:
        """Returns the formatted output string for the package."""
        # Helper to format numbers dynamically
        def fmt(val: float) -> str:
            return str(int(val)) if val.is_integer() else f"{val:.2f}"

        output = f"{self.id} {fmt(self.discount_amount)} {fmt(self.total_cost)}"
        if self.delivery_time is not None:
            output += f" {self.delivery_time:.2f}"
        return output

    def __repr__(self) -> str:
        return f"Package({self.id}, weight={self.weight}, dist={self.distance})"