"""
Assignment 3 Problem 3: find least expensive way to fulfill nugget order (or closest alternative)
July 27, 2025
Vishnu Chandrashekar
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

def calculate_cost(combo):
    return 3 * combo['Six_piece'] + 4 * combo['Nine_piece'] + 9 * combo['Twenty_two_piece']

def get_cheapest_combo(combos):
    return min(combos, key=calculate_cost)

def find_nearest_feasible(n):
    for i in range(n - 1, 0, -1):
        combos = find_combinations(i)
        if combos:
            return i, combos
    return None, []

def main():
    try:
        n = int(input("How many chicken nuggets would you like to order? "))
        options = find_combinations(n)

        if options:
            cheapest = get_cheapest_combo(options)
            cost = calculate_cost(cheapest)
            print(f"\nYou can order exactly {n} nuggets.")
            print("Cheapest option:")
            print(cheapest)
            print(f"Total cost: ${cost}")
        else:
            print(f"\n{n} nuggets is not a valid quantity.")
            nearest_n, nearest_options = find_nearest_feasible(n)
            if nearest_n:
                cheapest = get_cheapest_combo(nearest_options)
                cost = calculate_cost(cheapest)
                print(f"But you can order {nearest_n} nuggets instead.")
                print("Cheapest option:")
                print(cheapest)
                print(f"Total cost: ${cost}")
            else:
                print("Sorry, no valid quantity below your request can be fulfilled with available box sizes.")
    except ValueError:
        print("Please enter a valid integer.")

if __name__ == "__main__":
    main()
