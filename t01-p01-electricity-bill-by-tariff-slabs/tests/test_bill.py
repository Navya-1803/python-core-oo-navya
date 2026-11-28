"""Tests for electricity bill calculations."""

import pytest

from electricity_bill.bill import calculate_bill


def test_first_slab_is_free() -> None:
    """The first 100 units should have no energy charge."""
    bill = calculate_bill(100)

    assert bill["energy_charge"] == 0.00
    assert bill["fixed_charge"] == 50.00
    assert bill["total_payable"] == 50.00


def test_units_in_second_slab() -> None:
    """Units between 101 and 200 should cost Rs. 2.50 each."""
    bill = calculate_bill(150)

    assert bill["energy_charge"] == 125.00
    assert bill["total_payable"] == 175.00


def test_units_in_third_slab() -> None:
    """Units above 200 should use both paid slabs."""
    bill = calculate_bill(250)

    assert bill["energy_charge"] == 450.00
    assert bill["total_payable"] == 500.00


def test_zero_units() -> None:
    """Zero consumption should still include the fixed charge."""
    bill = calculate_bill(0)

    assert bill["energy_charge"] == 0.00
    assert bill["total_payable"] == 50.00


def test_negative_units_are_rejected() -> None:
    """Negative consumption should raise ValueError."""
    with pytest.raises(ValueError, match="cannot be negative"):
        calculate_bill(-1)


def test_exactly_200_units() -> None:
    """Exactly 200 units should not enter the third slab."""
    bill = calculate_bill(200)

    assert bill["energy_charge"] == 250.00
    assert bill["total_payable"] == 300.00