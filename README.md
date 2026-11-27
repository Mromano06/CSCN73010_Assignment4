
# Movie Ticket Booking System

A Python application that manages movie ticket bookings
while enforcing customer age requirements, ticket quantity
validation, and available seating capacity.

## Business Rules

- Customers must be at least 13 years old to book a ticket.
- Ticket booking quantities must be greater than zero.
- Bookings cannot exceed available seating capacity.
- Successful bookings reduce available seats from total.
- Sold-out movies cannot accept additional bookings.

## Automated Testing

The application includes two unit tests and eight automated
acceptance tests using the Given/When/Then format.

An Application Driver Layer separates acceptance tests
from the application implementation.

## Running Tests

    python -m pytest -v

## Building the Package

    python -m build

## Validating the Package

    python -m twine check --strict dist/*
