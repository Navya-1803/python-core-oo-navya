# T04-P02: Patient BMI Screening

## Problem Statement

A clinic application calculates BMI during patient check-in and categorizes
the patient for the doctor.

Implement bmi_and_category(weight_kg, height_m) to return the rounded BMI
and its category as a tuple.

Reject non-positive inputs using ValueError.

## BMI Categories

| BMI | Category |
|---|---|
| Below 18.5 | Underweight |
| Below 25 | Normal |
| Below 30 | Overweight |
| 30 or above | Obese |

## Concepts Used

- Function parameters
- Returning multiple values
- Tuple return types
- Conditional statements
- Input validation
- ValueError
- Type hints

## Project Structure

```text
t04-p02-patient-bmi-screening/
├── README.md
├── pyproject.toml
├── requirements-dev.txt
└── src/
    └── patient_bmi/
        ├── __init__.py
        └── screening.py