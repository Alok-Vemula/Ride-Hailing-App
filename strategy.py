# backend/patterns/strategy.py
from abc import ABC, abstractmethod

# --- OO Concepts: Composition & Polymorphism ---
# Composition: The FareCalculator 'has-a' FareStrategy. It doesn't inherit from it.
# This allows swapping the strategy at runtime.
# Polymorphism: The FareCalculator treats all strategy objects (NormalFare, SurgeFare)
# as the generic FareStrategy type and calls the same method (calculate) on them.

class FareStrategy(ABC):
    """
    The Strategy interface declares operations common to all supported versions
    of some algorithm.
    """
    @abstractmethod
    def calculate_fare(self, distance_km: float) -> float:
        pass

# --- Concrete Strategies ---

class NormalFareStrategy(FareStrategy):
    """Implements fare calculation for normal hours."""
    BASE_FARE = 50.0
    PER_KM_RATE = 12.0

    def calculate_fare(self, distance_km: float) -> float:
        return self.BASE_FARE + (distance_km * self.PER_KM_RATE)

class SurgePricingStrategy(FareStrategy):
    """Implements fare calculation during peak hours (surge pricing)."""
    BASE_FARE = 50.0
    PER_KM_RATE = 12.0
    SURGE_MULTIPLIER = 1.8

    def calculate_fare(self, distance_km: float) -> float:
        normal_fare = self.BASE_FARE + (distance_km * self.PER_KM_RATE)
        return normal_fare * self.SURGE_MULTIPLIER

class DiscountedFareStrategy(FareStrategy):
    """Implements fare calculation with a discount."""
    BASE_FARE = 50.0
    PER_KM_RATE = 12.0
    DISCOUNT_PERCENTAGE = 0.20 # 20% off

    def calculate_fare(self, distance_km: float) -> float:
        normal_fare = self.BASE_FARE + (distance_km * self.PER_KM_RATE)
        discount = normal_fare * self.DISCOUNT_PERCENTAGE
        return normal_fare - discount

# --- Context ---

class FareCalculator:
    """
    The Context defines the interface of interest to clients. It maintains a
    reference to one of the Strategy objects.
    """
    def __init__(self, strategy: FareStrategy):
        self._strategy = strategy

    def set_strategy(self, strategy: FareStrategy):
        self._strategy = strategy

    def calculate(self, distance_km: float) -> dict:
        fare = self._strategy.calculate_fare(distance_km)
        strategy_name = self._strategy.__class__.__name__.replace("Strategy", "")
        return {
            "strategy": f"{strategy_name} Fare",
            "distance_km": distance_km,
            "fare": round(fare, 2)
        }