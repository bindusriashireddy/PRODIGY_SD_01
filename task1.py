# ---------------------------------------------
# Temperature Conversion Program
# Converts temperature between Celsius, Fahrenheit, and Kelvin
# ---------------------------------------------

def celsius_to_fahrenheit(c):
    return (c * 9/5) + 32

def celsius_to_kelvin(c):
    return c + 273.15

def fahrenheit_to_celsius(f):
    return (f - 32) * 5/9

def kelvin_to_celsius(k):
    return k - 273.15


def main():
    print("======================================")
    print("   TEMPERATURE CONVERSION PROGRAM")
    print("======================================")
    print("Supported Units: Celsius (C), Fahrenheit (F), Kelvin (K)")
    print()

    try:
        temp = float(input("Enter the temperature value: "))
        unit = input("Enter the unit (C/F/K): ").strip().upper()

        if unit == 'C':
            f = celsius_to_fahrenheit(temp)
            k = celsius_to_kelvin(temp)
            print(f"\n{temp}°C is equal to:")
            print(f"{f:.2f}°F")
            print(f"{k:.2f} K")

        elif unit == 'F':
            c = fahrenheit_to_celsius(temp)
            k = celsius_to_kelvin(c)
            print(f"\n{temp}°F is equal to:")
            print(f"{c:.2f}°C")
            print(f"{k:.2f} K")

        elif unit == 'K':
            c = kelvin_to_celsius(temp)
            f = celsius_to_fahrenheit(c)
            print(f"\n{temp} K is equal to:")
            print(f"{c:.2f}°C")
            print(f"{f:.2f}°F")

        else:
            print("\nInvalid unit! Please enter C, F, or K.")

    except ValueError:
        print("\nInvalid input! Please enter a numeric temperature value.")


if __name__ == "__main__":
    main()
