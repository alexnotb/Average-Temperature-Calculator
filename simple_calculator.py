"""
Simple Average Temperature Calculator

A basic version that follows the exact requirements:
1. Take input from user (number of days)
2. Prompt user to enter temperature values
3. Calculate average temperature
4. Count how many temperatures are above average
"""

def simple_temperature_calculator():
    # Step 1: Get number of days
    num_days = int(input("Enter the number of days: "))
    
    # Step 2: Get temperature values
    temperatures = []
    print(f"Enter {num_days} temperature values:")
    
    for i in range(num_days):
        temp = float(input(f"Temperature {i+1}: "))
        temperatures.append(temp)
    
    # Step 3: Calculate average
    average = sum(temperatures) / len(temperatures)
    
    # Step 4: Count days above average
    above_average_count = 0
    for temp in temperatures:
        if temp > average:
            above_average_count += 1
    
    # Display results
    print(f"\nTemperatures: {temperatures}")
    print(f"Average temperature: {average:.2f}")
    print(f"Days above average: {above_average_count}")

if __name__ == "__main__":
    simple_temperature_calculator()