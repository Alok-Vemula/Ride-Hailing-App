document.addEventListener('DOMContentLoaded', () => {
    const API_URL = 'http://127.0.0.1:5001';

    // DOM Elements
    const bookingForm = document.getElementById('booking-form');
    const rideForm = document.getElementById('ride-form');
    const statusCard = document.getElementById('ride-status-card');
    const simControls = document.getElementById('simulation-controls');
    const notificationList = document.getElementById('notification-list');

    const bookBtn = document.getElementById('book-btn');
    const cancelBtn = document.getElementById('cancel-btn');
    const simAcceptBtn = document.getElementById('sim-accept-btn');
    const simCancelBtn = document.getElementById('sim-cancel-btn');

    // App State
    let currentRide = null;
    let statusInterval = null;

    // --- 1. COMMAND PATTERN (Invoker) ---
    // The form submission acts as the Invoker. It creates and sends a request
    // to the backend, which will instantiate and execute the BookRideCommand.
    rideForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        
        const riderId = document.getElementById('rider-name').value;
        const destination = document.getElementById('destination').value;
        const fareStrategy = document.querySelector('input[name="strategy"]:checked').value;

        if (!riderId || !destination) {
            addNotification("Please fill in all fields.", "error");
            return;
        }

        bookBtn.disabled = true;
        bookBtn.textContent = 'Requesting...';

        try {
            const response = await fetch(`${API_URL}/book_ride`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ rider_id: riderId, destination, fare_strategy: fareStrategy }),
            });
            const data = await response.json();
            
            if (data.ride_id) {
                currentRide = {
                    rideId: data.ride_id,
                    riderId: data.rider
                };
                updateUIAfterBooking(data);
                startStatusPolling();
            } else {
                throw new Error(data.error || 'Failed to book ride.');
            }
        } catch (error) {
            addNotification(`Error: ${error.message}`, 'error');
            resetUI();
        }
    });

    cancelBtn.addEventListener('click', async () => {
        if (!currentRide) return;

        // This click invokes the CancelRideCommand on the backend
        try {
            await fetch(`${API_URL}/cancel_ride`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ ride_id: currentRide.rideId }),
            });
            // The polling will pick up the "Cancelled" status change
        } catch (error) {
            addNotification(`Error: ${error.message}`, 'error');
        }
    });


    // --- 2. OBSERVER PATTERN (Frontend reflects notifications) ---
    // The frontend polls for status, which includes notifications generated
    // by the Observer pattern on the backend when the ride state changes.

    function startStatusPolling() {
        if (statusInterval) clearInterval(statusInterval);
        
        statusInterval = setInterval(async () => {
            if (!currentRide) {
                clearInterval(statusInterval);
                return;
            }
            try {
                const response = await fetch(`${API_URL}/ride_status/${currentRide.rideId}`);
                const data = await response.json();
                
                if (data.ride_details) {
                    updateStatusCard(data.ride_details);
                    // Display notifications from the Rider observer
                    updateNotifications(data.notifications);
                }
                 if (data.ride_details.status.includes('Cancelled') || data.ride_details.status.includes('Completed')) {
                    stopPollingAndReset();
                }

            } catch (error) {
                console.error('Polling error:', error);
                clearInterval(statusInterval);
            }
        }, 3000); // Poll every 3 seconds
    }

    // --- Simulation for Observer Pattern Triggers ---
    simAcceptBtn.addEventListener('click', () => triggerSimulation('accept_ride'));
    simCancelBtn.addEventListener('click', () => triggerSimulation('cancel_driver'));

    async function triggerSimulation(action) {
        if (!currentRide) return;
        try {
            await fetch(`${API_URL}/simulate/${action}`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ ride_id: currentRide.rideId }),
            });
            // The next poll will fetch the updated status
        } catch (error) {
            addNotification(`Simulation error: ${error.message}`, 'error');
        }
    }


    // --- UI Update Functions ---
    function updateUIAfterBooking(rideData) {
        bookingForm.style.display = 'none';
        statusCard.style.display = 'block';
        simControls.classList.remove('hidden');
        updateStatusCard(rideData);
    }

    function updateStatusCard(data) {
        document.getElementById('status-text').textContent = data.status;
        document.getElementById('dest-text').textContent = data.destination;

        const driverInfo = document.getElementById('driver-info');
        if (data.driver) {
            driverInfo.classList.remove('hidden');
            document.getElementById('driver-name').textContent = data.driver.name;
            document.getElementById('driver-car').textContent = data.driver.car;
            document.getElementById('driver-plate').textContent = data.driver.plate;
        } else {
            driverInfo.classList.add('hidden');
        }

        // --- 3. STRATEGY PATTERN (Display result) ---
        // The result of the chosen fare strategy is displayed here.
        const fareInfo = document.getElementById('fare-info');
        if (data.fare_details) {
            fareInfo.classList.remove('hidden');
            document.getElementById('fare-amount').textContent = data.fare_details.fare;
            document.getElementById('fare-strategy').textContent = data.fare_details.strategy;
        }
    }
    
    let lastNotificationCount = 0;
    function updateNotifications(notifications) {
        if (notifications.length > lastNotificationCount) {
             // To avoid re-rendering all notifications, just add the new ones
            const newNotifications = notifications.slice(lastNotificationCount);
            newNotifications.forEach(msg => addNotification(msg));
            lastNotificationCount = notifications.length;
        }
    }

    function addNotification(message, type = 'info') {
        const li = document.createElement('li');
        li.textContent = message;
        li.classList.add(type); // 'info' or 'error'
        notificationList.prepend(li);
    }
    
    function stopPollingAndReset() {
        clearInterval(statusInterval);
        cancelBtn.textContent = 'Ride Finished';
        cancelBtn.disabled = true;
        simControls.classList.add('hidden');
        // Optionally, reset to booking form after a delay
        setTimeout(resetUI, 5000);
    }

    function resetUI() {
        bookBtn.disabled = false;
        bookBtn.textContent = 'Request Ride';
        bookingForm.style.display = 'block';
        statusCard.style.display = 'none';
        simControls.classList.add('hidden');
        rideForm.reset();
        currentRide = null;
        lastNotificationCount = 0;
    }
});