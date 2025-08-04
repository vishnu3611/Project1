"""
Assignment 4 Problem 4: Return only fuzzy matches (exclude exact matches)
August 3rd, 2025
Vishnu Chandrashekar
"""

from string import *

def allMatchesIndices(srch_str, sub_str):
    """
    Reuse helper from Problem 2: find all start indices of sub_str in srch_str.
    """
    matches = []
    index = 0

    while True:
        pos = srch_str.find(sub_str, index)
        if pos == -1:
            break
        matches.append(pos)
        index = pos + 1
    return tuple(matches)


def fuzzyMatching(subOne, subTwo, subLength):
    """
    Reuse helper from Problem 3: return positions from subOne
    where a fuzzy alignment exists with subTwo.
    """
    results = []
    for pos in subOne:
        shifted_value = pos + subLength + 1
        if shifted_value in subTwo:
            results.append(pos)
    return tuple(results)


def fuzzyMatchesOnly(srch_str, sub_str):
    """
    Find fuzzy matches of a substring inside a string, excluding exact matches.

    Args:
        srch_str (str): The text to search.
        sub_str (str): The substring pattern to fuzzily locate.

    Returns:
        tuple: Starting indices of fuzzy matches only (no exact matches).
    """
    # Break substring into two parts: left piece and right piece
    # Example: "abcd" → ("a", "cd")
    results = []

    for i in range(len(sub_str)):
        left = sub_str[:i]
        right = sub_str[i+1:]

        subOne = allMatchesIndices(srch_str, left) if left else ()
        subTwo = allMatchesIndices(srch_str, right) if right else ()
        if left:
            subLen = len(left)
        else:
            subLen = 0

        fuzzy_hits = fuzzyMatching(subOne, subTwo, subLen)
        results.extend(fuzzy_hits)

    # Remove exact matches
    exact_matches = allMatchesIndices(srch_str, sub_str)
    results = tuple(sorted(set(results) - set(exact_matches)))

    return results


# ----------------------------------
# Testing Section
# ----------------------------------

# Example: searching "abcd" in "abcdefgabad"
# Exact match of "abcd" starts at 0
# Fuzzy match like "a*cd" also starts at 0 → excluded
# Should return no fuzzy-only matches
# print(fuzzyMatchesOnly("abcdefgabad", "abcd"))  # Expected: ()

# Example with slight variation
# print(fuzzyMatchesOnly("xxabxdxx", "abcd"))  # Expected: (2,)