"""
Test script to demonstrate the temperature calculator with sample data
"""

def test_temperature_calculator():
    # Sample test data
    temperatures = [22.5, 25.0, 20.1, 28.3, 19.8]
    
    print("Temperature Calculator Test")
    print("=" * 35)
    print(f"Sample temperatures: {temperatures}")
    
    # Calculate average
    average_temp = sum(temperatures) / len(temperatures)
    print(f"Average temperature: {average_temp:.2f}°")
    
    # Count days above average
    days_above_average = sum(1 for temp in temperatures if temp > average_temp)
    print(f"Number of days above average: {days_above_average}")
    
    # Show which days were above average
    print("\nDays with temperatures above average:")
    for i, temp in enumerate(temperatures, 1):
        if temp > average_temp:
            print(f"  Day {i}: {temp}° (difference: +{temp - average_temp:.2f}°)")

if __name__ == "__main__":
    test_temperature_calculator()