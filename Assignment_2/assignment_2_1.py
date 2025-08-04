"""
Assignment 2_1: Working with Prime Numbers
July 20, 2025
Vishnu Rajan Chandrashekar
"""

from math import sqrt

# Function to check if a number is prime
def is_prime(n):
    if n <= 1:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    max_divisor = int(sqrt(n)) + 1
    for i in range(3, max_divisor, 2):
        if n % i == 0:
            return False
    return True

# Main logic to find the 450th prime number
prime_count = 0
number = 2
primes = []

while prime_count < 450:
    if is_prime(number):
        primes.append(number)
        prime_count += 1

        # Print progress every 50 primes
        if prime_count % 50 == 0:
            print(f"{prime_count} prime numbers found so far.")

    number += 1

# Final result
print(f"\nThe 450th prime number is: {primes[-1]}")
