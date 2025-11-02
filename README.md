# Average Temperature Calculator

This Python program calculates the average temperature from user input and determines how many days had temperatures above the average.

## Features

1. **User Input**: Prompts the user to enter the number of days
2. **Temperature Collection**: Collects temperature values for each day
3. **Average Calculation**: Computes the average temperature
4. **Above-Average Analysis**: Counts and displays how many days were above average

## How to Run

1. Make sure you have Python installed on your system
2. Navigate to the project directory
3. Run the program:
   ```bash
   python temperature_calculator.py
   ```

## Example Usage

```
Average Temperature Calculator
===================================
Enter the number of days: 5

Please enter the temperature for each of the 5 days:
Day 1: 22.5
Day 2: 25.0
Day 3: 20.1
Day 4: 28.3
Day 5: 19.8

===================================
RESULTS:
===================================
Temperatures entered: [22.5, 25.0, 20.1, 28.3, 19.8]
Average temperature: 23.14°
Number of days above average: 2

Days with temperatures above average:
  Day 2: 25.0° (difference: +1.86°)
  Day 4: 28.3° (difference: +5.16°)
```

## Program Flow

1. **Input Validation**: The program validates user input to ensure:
   - Number of days is a positive integer
   - Temperature values are valid numbers (integers or floats)

2. **Calculation**: 
   - Average temperature = Sum of all temperatures / Number of days
   - Days above average = Count of temperatures > average

3. **Output**: 
   - Displays all entered temperatures
   - Shows the calculated average temperature (rounded to 2 decimal places)
   - Reports the count of days above average
   - Lists specific days that were above average with their differences

## Error Handling

The program includes error handling for:
- Non-numeric input for number of days
- Non-numeric input for temperature values
- Zero or negative number of days