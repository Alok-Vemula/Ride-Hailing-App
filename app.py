# backend/app.py
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from patterns.command import BookRideCommand, CancelRideCommand
from patterns.services import RideService, rides_db, riders_db
import random

app = Flask(__name__, static_folder='../frontend', static_url_path='/')
CORS(app) # Allow requests from the frontend

# The Invoker is implicitly the API endpoint handler.
# It creates a command and executes it.
ride_service = RideService() # The Receiver

# --- API Endpoints ---

@app.route('/')
def index():
    return send_from_directory('../frontend', 'index.html')

@app.route('/book_ride', methods=['POST'])
def book_ride_endpoint():
    data = request.json
    # The endpoint creates the command object...
    command = BookRideCommand(
        ride_service=ride_service,
        rider_id=data['rider_id'],
        destination=data['destination'],
        fare_strategy=data['fare_strategy']
    )
    # ...and executes it.
    result = command.execute()
    return jsonify(result)

@app.route('/cancel_ride', methods=['POST'])
def cancel_ride_endpoint():
    data = request.json
    command = CancelRideCommand(ride_service, ride_id=data['ride_id'])
    result = command.execute()
    return jsonify(result)

@app.route('/ride_status/<int:ride_id>', methods=['GET'])
def get_ride_status(ride_id):
    if ride_id in rides_db:
        ride = rides_db[ride_id]
        rider_name = ride.get_state()['rider']
        notifications = riders_db[rider_name].notifications
        return jsonify({
            "ride_details": ride.get_state(),
            "notifications": notifications
        })
    return jsonify({"error": "Ride not found"}), 404

# --- Simulation Endpoints (to trigger Observer notifications) ---

@app.route('/simulate/accept_ride', methods=['POST'])
def accept_ride_simulation():
    data = request.json
    ride_id = data['ride_id']
    if ride_id in rides_db:
        ride = rides_db[ride_id]
        driver_info = {
            "name": random.choice(["John", "Maria", "David"]),
            "car": "Toyota Prius",
            "plate": f"XYZ-{random.randint(100,999)}"
        }
        ride.set_status("Driver accepted", driver_info=driver_info)
        return jsonify(ride.get_state())
    return jsonify({"error": "Ride not found"}), 404

@app.route('/simulate/cancel_driver', methods=['POST'])
def cancel_driver_simulation():
    data = request.json
    ride_id = data['ride_id']
    if ride_id in rides_db:
        ride = rides_db[ride_id]
        ride.set_status("Cancelled by driver")
        return jsonify(ride.get_state())
    return jsonify({"error": "Ride not found"}), 404

if __name__ == '__main__':
    app.run(debug=True, port=5001)