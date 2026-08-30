# Hotel Management System 🏨

A Flask and SQLite web application for managing hotel rooms, guest accounts, and bookings.

## Features

- User signup and login
- Room dashboard with availability and pricing
- Room booking workflow
- View and cancel personal bookings
- Booking bill/details view
- SQLite-backed persistence

## Tech stack

- Python
- Flask
- SQLite
- Jinja templates

## Run locally

    python -m venv venv
    source venv/bin/activate
    pip install flask
    python app.py

On Windows, activate the environment with venv\Scripts\activate instead. Then open http://127.0.0.1:5000 in your browser.

## Main routes

- /login and /signup — account access
- /dashboard — browse rooms
- /book — create a booking
- /mybookings — view bookings
- /cancel/<id> — cancel a booking
- /bill/<id> — view booking details
