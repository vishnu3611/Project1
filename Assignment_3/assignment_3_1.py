"""
Assignment 3_1:  Quantities of chicken nuggets that fit within available order quantities
July 27, 2025
Vishnu Rajan Chandrashekar
"""

def find_combinations(n):
    combinations = []

    for a in range(n // 6 + 1):
        for b in range(n // 9 + 1):
            for c in range(n // 22 + 1):
                if 6 * a + 9 * b + 22 * c == n:
                    combo = {
                        'Six_piece': a,
                        'Nine_piece': b,
                        'Twenty_two_piece': c
                    }
                    combinations.append(combo)
    
    return combinations

def main():
    try:
        n = int(input("How many chicken nuggets would you like to order? "))
        options = find_combinations(n)
        
        if options:
            print(f"\nFor an order size of {n}, choose from the following {len(options)} option(s):")
            for option in options:
                print(option)
        else:
            print(f"\nSorry, it is not possible to order exactly {n} chicken nuggets with available box sizes.")
    except ValueError:
        print("Please enter a valid integer.")

if __name__ == "__main__":
    main()