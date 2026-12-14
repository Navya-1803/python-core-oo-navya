# Problem 2.3 - Multi-Warehouse Stock Consolidation

## Problem Statement

A retailer maintains stock quantities for each SKU across two warehouses.

The application must:
- Merge both warehouse dictionaries.
- Add quantities for matching SKUs.
- Include SKUs available in only one warehouse.
- Identify SKUs at or below the reorder level.
- Return low-stock SKUs in sorted order.

## Concepts Used

- Dictionaries
- Dictionary copying
- Dictionary iteration
- dict.get()
- Dictionary merging
- sorted()
- Tuple return values
- Type hints

## Project Structure

src/stock_consolidation/
- __init__.py
- consolidation.py

## Setup

```powershell
uv pip install -r requirements-dev.txt
uv pip install -e .