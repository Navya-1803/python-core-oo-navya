# Problem 2.2 - Delivery Route Waypoints with Tuples

## Problem Statement

A food-delivery application stores delivery stops as latitude and
longitude tuples.

Given a list of coordinate tuples:
- Unpack the starting and ending coordinates.
- Calculate the bounding box.
- Demonstrate tuple immutability using TypeError.

## Concepts Used

- Tuples
- Tuple unpacking
- Immutability
- Lists
- min() and max()
- Type aliases
- Type hints
- Exception handling

## Project Structure

src/route_waypoints/
- __init__.py
- waypoints.py

## Setup

```powershell
uv pip install -r requirements-dev.txt
uv pip install -e .