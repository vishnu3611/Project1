"""
Assignment 4 Problem 3: Identify fuzzy matches between substrings
August 3rd, 2025
Vishnu Chandrashekar
"""

from string import *

def fuzzyMatching(subOne, subTwo, subLength):
    """
    Identify fuzzy matches where all but one character of a substring matches.

    Args:
        subOne (tuple): Starting positions of the first substring.
        subTwo (tuple): Starting positions of the second substring.
        subLength (int): Length of the first substring.

    Returns:
        tuple: Starting positions in subOne that qualify as fuzzy matches.
    """
    results = []

    for pos in subOne:
        shifted_value = pos + subLength + 1
        if shifted_value in subTwo:
            results.append(pos)

    return tuple(results)


# ----------------------------------
# Testing Section
# ----------------------------------

# Example based on instructions:
# First substring: "a" → allMatchesIndices("abcdefgabad", "a") = (0, 7, 9)
# Second substring: "cd" → allMatchesIndices("abcdefgabad", "cd") = (2,)
# Length of first substring = len("a") = 1
# Expected fuzzy match = (0,)

# print(fuzzyMatching((0, 7, 9), (2,), 1))   # Expected: (0,)