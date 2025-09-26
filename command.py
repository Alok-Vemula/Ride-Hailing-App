# backend/patterns/command.py
from abc import ABC, abstractmethod

# --- OO Concepts: Encapsulation & Decoupling ---
# Encapsulation: A request (e.g., booking a ride) is wrapped as a Command object,
# containing all necessary information (receiver, parameters).
# Decoupling: The Invoker (the API endpoint) doesn't know anything about the
# Receiver's (RideService) implementation. It only knows how to execute a command.

class Command(ABC):
    """
    The Command interface declares a method for executing a command.
    """
    @abstractmethod
    def execute(self):
        pass

# --- Receiver ---
# This class contains the core business logic.
# It is defined in services.py to keep concerns separated.
from .services import RideService

# --- Concrete Commands ---

class BookRideCommand(Command):
    """
    A concrete command to book a new ride.
    """
    def __init__(self, ride_service: RideService, rider_id: str, destination: str, fare_strategy: str):
        self._ride_service = ride_service
        self._rider_id = rider_id
        self._destination = destination
        self._fare_strategy = fare_strategy

    def execute(self):
        print(f"Executing BookRideCommand for rider {self._rider_id}")
        return self._ride_service.book_ride(self._rider_id, self._destination, self._fare_strategy)

class CancelRideCommand(Command):
    """
    A concrete command to cancel an existing ride.
    """
    def __init__(self, ride_service: RideService, ride_id: int):
        self._ride_service = ride_service
        self._ride_id = ride_id

    def execute(self):
        print(f"Executing CancelRideCommand for ride {self._ride_id}")
        return self._ride_service.cancel_ride(self._ride_id)

class RateRideCommand(Command):
    """
    A concrete command to rate a completed ride.
    """
    def __init__(self, ride_service: RideService, ride_id: int, rating: int):
        self._ride_service = ride_service
        self._ride_id = ride_id
        self._rating = rating

    def execute(self):
        print(f"Executing RateRideCommand for ride {self._ride_id} with rating {self._rating}")
        return self._ride_service.rate_ride(self._ride_id, self._rating)