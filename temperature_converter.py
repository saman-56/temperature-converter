#!/usr/bin/env python3
"""
Temperature Converter: Celsius / Fahrenheit / Kelvin
"""

UNIT_SYNONYMS = {
    "c": "C", "celsius": "C", "celcius": "C", "centigrade": "C",
    "f": "F", "fahrenheit": "F",
    "k": "K", "kelvin": "K"
}

ABSOLUTE_ZERO = {
    "C": -273.15,
    "F": -459.67,
    "K": 0.0
}

def normalize_unit(raw: str) -> str:
    s = "".join(ch for ch in raw.strip().lower() if ch.isalpha())
    if s in UNIT_SYNONYMS:
        return UNIT_SYNONYMS[s]
    raise ValueError("Unit must be C, F, or K (or words like 'Celsius', 'Fahrenheit', 'Kelvin').")

def validate_temperature(value: float, unit: str) -> None:
    min_allowed = ABSOLUTE_ZERO[unit]
    if value < min_allowed:
        raise ValueError(
            f"Temperature below absolute zero for {unit}. Minimum is {min_allowed} {unit}."
        )

def convert_from(value: float, unit: str):
    if unit == "C":
        c = value
        f = c * 9/5 + 32
        k = c + 273.15
    elif unit == "F":
        f = value
        c = (f - 32) * 5/9
        k = (f + 459.67) * 5/9
    elif unit == "K":
        k = value
        c = k - 273.15
        f = k * 9/5 - 459.67
    return {"C": c, "F": f, "K": k}

def main():
    print("=== Temperature Converter (C / F / K) ===")
    try:
        temp_str = input("Enter temperature value: ").strip()
        value = float(temp_str)
    except ValueError:
        print("Please enter a valid number.")
        return

    try:
        unit_str = input("Enter the unit (C/F/K or full name): ")
        unit = normalize_unit(unit_str)
    except ValueError as e:
        print(e)
        return

    try:
        validate_temperature(value, unit)
    except ValueError as e:
        print(e)
        return

    results = convert_from(value, unit)
    print("\nConverted values:")
    for u in ("C", "F", "K"):
        if u != unit:
            print(f"• {results[u]:.2f} {u}")

if __name__ == "__main__":
    main()
