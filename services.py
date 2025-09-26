# backend/patterns/services.py
from .observer import RideRequest, Rider
from .strategy import FareCalculator, NormalFareStrategy, SurgePricingStrategy, DiscountedFareStrategy
import random

# In-memory storage (for demonstration purposes)
riders_db = {}
rides_db = {}

class RideService:
    """
    The Receiver class. It contains the core business logic for ride management.
    It knows how to perform all the operations associated with a request.
    """
    def book_ride(self, rider_id: str, destination: str, strategy_name: str) -> dict:
        if rider_id not in riders_db:
            riders_db[rider_id] = Rider(name=rider_id)

        rider = riders_db[rider_id]
        ride_id = len(rides_db) + 1
        distance = round(random.uniform(5.0, 25.0), 1) # Simulate distance

        # Strategy Pattern in action
        if strategy_name == "surge":
            strategy = SurgePricingStrategy()
        elif strategy_name == "discount":
            strategy = DiscountedFareStrategy()
        else:
            strategy = NormalFareStrategy()

        fare_calculator = FareCalculator(strategy)
        fare_details = fare_calculator.calculate(distance)

        # Observer Pattern in action
        ride_request = RideRequest(ride_id, rider.name, {
            "destination": destination,
            "fare_details": fare_details
        })
        ride_request.attach(rider) # The rider observes their own ride request

        rides_db[ride_id] = ride_request
        return ride_request.get_state()

    def cancel_ride(self, ride_id: int) -> dict:
        if ride_id in rides_db:
            ride = rides_db[ride_id]
            ride.set_status("Cancelled by user")
            return ride.get_state()
        return {"error": "Ride not found"}

    def rate_ride(self, ride_id: int, rating: int) -> dict:
        if ride_id in rides_db:
            ride = rides_db[ride_id]
            # In a real app, you'd save this rating to the ride object
            ride.set_status(f"Completed and Rated {rating} stars")
            return ride.get_state()
        return {"error": "Ride not found"}