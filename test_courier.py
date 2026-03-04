import unittest
from models import Package, Offer, OFFERS
from services import find_optimal_shipment, schedule_deliveries

class TestCourierCost(unittest.TestCase):
    def test_offer_eligibility(self):
        offer = OFFERS["OFR001"]
        # Eligible: dist < 200, weight 70-200
        self.assertTrue(offer.is_eligible(100, 75))
        self.assertFalse(offer.is_eligible(250, 75))
        self.assertFalse(offer.is_eligible(100, 50))

    def test_cost_calculation_with_offer(self):
        # PKG3 100 10 100 OFR003
        # Cost = 100 + (10*10) + (100*5) = 700
        # Offer OFR003 (5%): dist 50-250, weight 10-150 -> Eligible
        # Discount = 35.0, Total = 665.0
        pkg = Package("PKG3", 10.0, 100.0, "OFR003")
        pkg.calculate_cost(100.0)
        self.assertEqual(pkg.discount_amount, 35.0)
        self.assertEqual(pkg.total_cost, 665.0)

    def test_invalid_package(self):
        with self.assertRaises(ValueError):
            Package("BAD", -1, 10, "NA")

class TestCourierScheduling(unittest.TestCase):
    def test_shipment_optimization(self):
        pkgs = [
            Package("P1", 50, 30),
            Package("P2", 75, 125),
            Package("P3", 175, 100),
            Package("P4", 110, 60),
            Package("P5", 155, 95),
        ]
        # At capacity 200, it should pick P2 and P4 (75+110=185) 
        # because 2 packages > 1 package (P3 or P5)
        shipment = find_optimal_shipment(pkgs, 200)
        ids = [p.id for p in shipment]
        self.assertIn("P2", ids)
        self.assertIn("P4", ids)
        self.assertEqual(len(shipment), 2)

if __name__ == "__main__":
    unittest.main()
