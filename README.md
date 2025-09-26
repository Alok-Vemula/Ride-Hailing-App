Ride-Hailing App: A Behavioral Design Patterns Demo
This project is a full-fledged web application simulating a ride-hailing service like Uber or Ola. It is designed to demonstrate the practical implementation of key Behavioral Design Patterns (Observer, Strategy, and Command) using Object-Oriented Programming (OOP) concepts.

The application features a Python/Flask backend that handles all business logic and a modern, animated frontend built with HTML, CSS, and JavaScript.

✨ Features
Ride Booking: Users can request a ride by providing their name and destination.
Dynamic Fare Calculation: The app supports multiple pricing models (Normal, Surge, Discounted) that can be selected at runtime.
Real-Time Notifications: Users receive instant notifications about their ride status (e.g., when a driver accepts or cancels).
Ride Management: Users can cancel their requested rides.
Interactive UI: A sleek, modern, and animated user interface for a smooth user experience.
🛠️ Technology Stack
Backend: Python 3, Flask
Frontend: HTML5, CSS3 (with Flexbox and Animations), JavaScript (ES6+)
Design Patterns: Observer, Strategy, Command
Core Concepts: Object-Oriented Programming (Encapsulation, Polymorphism, Abstraction, Composition)
📐 Design Patterns Implemented
This project is a practical showcase of how behavioral patterns solve common software design problems.

1. Observer Pattern
OO Concepts Applied: Encapsulation, Polymorphism.
Purpose: To create a one-to-many dependency between objects so that when one object (the Subject) changes its state, all its dependents (Observers) are notified and updated automatically.
Implementation:
Subject: The RideRequest class. It maintains a list of observers and its current status ('searching', 'accepted', 'cancelled').
Observer: The Rider class. It implements an update() method to receive notifications.
How it works: When a ride is booked, the Rider object is attached as an observer to the RideRequest subject. When an event occurs (like a driver accepting the ride), the RideRequest's set_status() method is called, which in turn calls notify(). This method iterates through all attached observers and calls their update() method, pushing a new notification message to the rider.
2. Strategy Pattern
OO Concepts Applied: Composition, Polymorphism.
Purpose: To define a family of algorithms, encapsulate each one, and make them interchangeable. This lets the algorithm vary independently from clients that use it.
Implementation:
Context: The FareCalculator class. It holds a reference to a strategy object.
Strategy (Interface): The abstract FareStrategy class, which defines the calculate_fare() method.
Concrete Strategies: NormalFareStrategy, SurgePricingStrategy, and DiscountedFareStrategy. Each provides a different implementation for calculate_fare().
How it works: When a user books a ride, they select a fare type on the frontend. The backend creates the appropriate strategy object (e.g., SurgePricingStrategy) and passes it to the FareCalculator. The calculator then calls the calculate_fare() method on whatever strategy object it was given, without needing to know the specific calculation logic.
3. Command Pattern
OO Concepts Applied: Encapsulation, Decoupling.
Purpose: To turn a request into a stand-alone object that contains all information about the request. This lets you parameterize methods with different requests, delay or queue a request's execution, and support undoable operations.
Implementation:
Command (Interface): The abstract Command class with an execute() method.
Concrete Commands: BookRideCommand, CancelRideCommand, RateRideCommand. Each command encapsulates a request and holds a reference to the receiver that will perform the action.
Receiver: The RideService class. It contains the actual business logic for booking, canceling, or rating a ride.
Invoker: The Flask API endpoints (e.g., /book_ride).
How it works: When a user clicks "Request Ride" on the frontend, a request is sent to the /book_ride endpoint (the Invoker). The endpoint doesn't directly call the RideService. Instead, it creates a BookRideCommand object, populating it with the RideService (the Receiver) and the request parameters. It then calls command.execute(), which in turn calls the appropriate method on the RideService. This decouples the API layer from the business logic layer.