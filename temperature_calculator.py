"""
Average Temperature Calculator

This program:
1. Takes an input from the user for the number of days
2. Prompts the user to enter temperature values for each day
3. Calculates the average temperature
4. Counts how many days are above the average temperature
"""

def main():
    print("Average Temperature Calculator")
    print("=" * 35)
    
    # Step 1: Get the number of days from user
    while True:
        try:
            num_days = int(input("Enter the number of days: "))
            if num_days <= 0:
                print("Please enter a positive number of days.")
                continue
            break
        except ValueError:
            print("Please enter a valid integer.")
    
    # Step 2: Get temperature values for each day
    temperatures = []
    print(f"\nPlease enter the temperature for each of the {num_days} days:")
    
    for day in range(1, num_days + 1):
        while True:
            try:
                temp = float(input(f"Day {day}: "))
                temperatures.append(temp)
                break
            except ValueError:
                print("Please enter a valid temperature value.")
    
    # Step 3: Calculate the average temperature
    average_temp = sum(temperatures) / len(temperatures)
    
    # Step 4: Count how many days are above average
    days_above_average = sum(1 for temp in temperatures if temp > average_temp)
    
    # Display results
    print("\n" + "=" * 35)
    print("RESULTS:")
    print("=" * 35)
    print(f"Temperatures entered: {temperatures}")
    print(f"Average temperature: {average_temp:.2f}°")
    print(f"Number of days above average: {days_above_average}")
    
    # Show which days were above average
    if days_above_average > 0:
        print("\nDays with temperatures above average:")
        for i, temp in enumerate(temperatures, 1):
            if temp > average_temp:
                print(f"  Day {i}: {temp}° (difference: +{temp - average_temp:.2f}°)")
    else:
        print("\nNo days had temperatures above the average.")

if __name__ == "__main__":
    main()