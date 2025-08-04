"""
Assignment 2_2: Prime Numbers Log Sum
July 20, 2025
Vishnu Rajan Chandrashekar
"""

from math import *

# Function to check if a number is prime
def is_prime(num):
    if num <= 1:
        return False
    if num == 2:
        return True
    if num % 2 == 0:
        return False
    for i in range(3, int(sqrt(num)) + 1, 2):
        if num % i == 0:
            return False
    return True

# List of test values to demonstrate convergence
test_values = [1000, 5000, 10000, 20000, 50000]

# Loop over each value of n and calculate the sum of logs of prime numbers
for n in test_values:
    log_sum = 0  # Initialize sum of logs

    for i in range(2, n + 1):
        if is_prime(i):
            log_sum += log(i)  # Add natural log if prime

    ratio = log_sum / n  # Calculate convergence ratio

    # Display the results clearly
    print(f"\nFor n = {n}:")
    print(f"  Sum of logs of prime numbers = {log_sum:.2f}")
    print(f"  Ratio (sum / n) = {ratio:.5f}")