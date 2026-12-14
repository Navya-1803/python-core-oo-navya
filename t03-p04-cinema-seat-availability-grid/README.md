# T03-P04: Cinema Seat Availability Grid

## Problem Statement

A cinema stores its seating arrangement as a 2D list where 1 represents a
booked seat and 0 represents a free seat.

Generate free seat labels, calculate row occupancy percentages, and calculate
column occupancy using zip(*grid).

## Concepts Used

- Nested list comprehensions
- enumerate()
- sum()
- zip(*grid)
- 2D list processing
- Percentage calculation

## Project Structure

```text
t03-p04-cinema-seat-availability-grid/
├── README.md
├── pyproject.toml
├── requirements-dev.txt
└── src/
    └── cinema_seats/
        ├── __init__.py
        └── availability.py