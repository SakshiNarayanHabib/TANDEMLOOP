def count_multiples(input_list):
    # Initialize a dictionary to store counts of multiples
    multiples_count = {i: 0 for i in range(1, 10)}

    # Iterate over each number in the input list
    for number in input_list:
        for i in range(1, 10):
            if number % i == 0:  # Check if the number is divisible by i
                multiples_count[i] += 1

    return multiples_count


# Runtime input from the user
try:
    # Taking input as a space-separated string, then converting to a list of integers
    input_list = list(map(int, input("Enter a list of numbers separated by spaces: ").split()))
    
    # Generate the multiples count and print the result
    output = count_multiples(input_list)
    print(f"Multiples count: {output}")
except ValueError:
    print("Invalid input! Please enter valid integers separated by spaces.")

