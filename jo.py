def josephus(n: int, k: int) -> int:
   
    survivor = 0  
    for i in range(2, n + 1):
        survivor = (survivor + k) % i
    return survivor + 1  
    Convert from 0-indexed to 1-indexed


def get_elimination_order(n: int, k: int) -> list:

    people = list(range(1, n + 1))
    idx = 0
    eliminated = []
    while people:
        idx = (idx + k - 1) % len(people)
        eliminated.append(people.pop(idx))
    return eliminated


def main():
    print("=" * 40)
    print("       JOSEPHUS PROBLEM SOLVER")
    print("=" * 40)



    print("\n" + "-" * 40)
    try:
        n_input = int(input("Enter number of people (n): "))
        k_input = int(input("Enter step count (k): "))
        
        if n_input < 1 or k_input < 1:
            print("  Please enter positive integers only.")
            return

        survivor = josephus(n_input, k_input)
        print(f"\nThe survivor is at position: {survivor}")

        # Ask if they want to see the elimination order
        show_order = input("Show full elimination order? (y/n): ").strip().lower()
        if show_order == 'y':
            elim = get_elimination_order(n_input, k_input)
            print(f"   Elimination order: {elim}")

    except ValueError:
        print(" Invalid input! Please enter whole numbers.")

if __name__ == "__main__":
    main()