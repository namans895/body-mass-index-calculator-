def calculate_bmi(weight, height):
    """
    Calculates and returns the BMI value.

    Parameters:
        weight (float): Weight in kilograms
        height (float): Height in meters

    Returns:
        float: BMI value rounded to 2 decimal places
    """
    if height <= 0 or weight <= 0:
        raise ValueError("Height and weight must be positive values.")

    bmi = weight / (height ** 2)  # BMI formula
    return round(bmi, 2)


def get_bmi_category(bmi):
    """
    Returns the BMI category string based on the BMI value.

    Parameters:
        bmi (float): Calculated BMI value

    Returns:
        str: Category label
    """
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 25:
        return "Normal Weight"
    elif bmi < 30:
        return "Overweight"
    else:
        return "Obese"


def display_bmi_report(name, weight, height):
    """
    Displays the full BMI report for a person.

    Parameters:
        name (str)  : Person's name
        weight (float): Weight in kg
        height (float): Height in meters
    """
    bmi = calculate_bmi(weight, height)
    category = get_bmi_category(bmi)

    print(f"  Name    : {name}")
    print(f"  Weight  : {weight} kg")
    print(f"  Height  : {height} m")
    print(f"  BMI     : {bmi}")
    print(f"  Category: {category}")
    print("-" * 30)


# ─── Sample Inputs & Outputs ───
print("📊 BMI Calculator Report")
print("=" * 30)

test_cases = [
    ("Rahul",   45,   1.70),   # Underweight
    ("Priya",   60,   1.65),   # Normal Weight
    ("Anil",    80,   1.72),   # Overweight
    ("Sunita", 100,   1.68),   # Obese
]

for name, weight, height in test_cases:
    display_bmi_report(name, weight, height)