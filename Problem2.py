def generate_series(a):
    # Initialize the first odd number
    result = []
    for i in range(1, a * 2, 2):  # Step by 2 to generate odd numbers
        result.append(i)
    
    # Return the result as a comma-separated string
    return ', '.join(map(str, result))

# Runtime input from the user
try:
    a = int(input("Enter a number (a): "))  # Take input as an integer
    if a < 1:
        print("Please enter a positive integer.")
    else:
        # Generate the series and print the result
        series = generate_series(a)
        print(f"The generated series for a = {a} is: {series}")
except ValueError:
    print("Invalid input! Please enter a valid integer.")
