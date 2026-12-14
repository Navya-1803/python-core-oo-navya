"""Calculate BMI and categorize patients."""

def bmi_and_category(weight_kg: float, height_m: float) -> tuple[float, str]:
    """Calculate BMI and return its value and category."""

    if weight_kg <= 0 or height_m <= 0:
        raise ValueError("Weight and height must be positive.")

    bmi = weight_kg / (height_m**2)
    rounded_bmi = round(bmi, 2)

    if bmi < 18.5:
        category = "Underweight"
    elif bmi < 25:
        category = "Normal"
    elif bmi < 30:
        category = "Overweight"
    else:
        category = "Obese"

    return rounded_bmi, category


def main() -> None:
    """Run the patient BMI screening examples."""

    print(bmi_and_category(70, 1.75))
    print(bmi_and_category(95, 1.70))


if __name__ == "__main__":
    main()