unit = input("Enter the unit you want to convert from (C for Celsius, F for Fahrenheit): ")
temp = float(input("Enter the temperature value: "))
if unit == 'C':
    # Convert Celsius to Fahrenheit
    converted_temp = (temp * 9/5) + 32
    print(f"{temp}°C is equal to {converted_temp}°F")
elif unit == 'F':
    # Convert Fahrenheit to Celsius
    converted_temp = (temp - 32) * 5/9
    print(f"{temp}°F is equal to {converted_temp}°C")
else:
    print("Invalid unit. Please enter 'C' or 'F'.")