# backend/patterns/observer.py
from abc import ABC, abstractmethod

# --- OO Concepts: Encapsulation & Polymorphism ---
# Encapsulation: The Subject's state (observers list, ride status) is hidden.
# It can only be modified via its public methods (attach, detach, set_status).
# Polymorphism: The notify() method iterates through a list of Observers,
# each with a different concrete implementation of the update() method,
# yet they are all treated as the generic Observer type.

class Observer(ABC):
    """
    The Observer interface declares the update method, used by subjects.
    """
    @abstractmethod
    def update(self, subject):
        pass

class Subject(ABC):
    """
    The Subject interface declares a set of methods for managing subscribers.
    """
    @abstractmethod
    def attach(self, observer: Observer):
        pass

    @abstractmethod
    def detach(self, observer: Observer):
        pass

    @abstractmethod
    def notify(self):
        pass

# --- Concrete Implementation ---

class RideRequest(Subject):
    """
    The Concrete Subject (RideRequest) owns some important state and notifies
    observers when the state changes.
    """
    _status: str = None
    _observers = []
    _ride_details = {}

    def __init__(self, ride_id, rider, details):
        self._ride_details = {"ride_id": ride_id, "rider": rider, **details}
        self.set_status("Searching for a driver...")

    def attach(self, observer: Observer):
        print("RideRequest: Attached an observer.")
        self._observers.append(observer)

    def detach(self, observer: Observer):
        self._observers.remove(observer)

    def notify(self):
        """Trigger an update in each subscriber."""
        print("RideRequest: Notifying observers...")
        for observer in self._observers:
            observer.update(self)

    def set_status(self, new_status, driver_info=None):
        """
        A business logic method that changes the state and notifies observers.
        """
        print(f"\nRideRequest: Status is changing to '{new_status}'")
        self._status = new_status
        if driver_info:
            self._ride_details['driver'] = driver_info
        self.notify()

    def get_state(self):
        return {
            "status": self._status,
            **self._ride_details
        }


class Rider(Observer):
    """
    Concrete Observers react to the updates issued by the Subject they had been
    attached to.
    """
    def __init__(self, name):
        self.name = name
        self.notifications = []

    def update(self, subject: Subject):
        state = subject.get_state()
        message = f"Hi {self.name}, your ride status is now: '{state['status']}'"
        if 'driver' in state:
            message += f". Driver {state['driver']['name']} is on the way!"
        print(f"Rider {self.name}: Received notification -> {message}")
        self.notifications.append(message)