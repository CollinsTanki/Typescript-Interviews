# ANSI escape code for red color
RED = "\033[91m"

# Reset terminal color
RESET = "\033[0m"


def main():

    # Prompt user for number of guests
    n = int(input("Enter number of guests: "))

    # Store seen names
    seen = set()

    # Store unique names
    unique_names = []

    # Store duplicates
    duplicates = []

    print("\nEnter guest names:\n")

    # Read guest names
    for i in range(n):

        name = input(f"Guest {i + 1}: ").strip()

        # Check duplicates
        if name in seen:
            duplicates.append(name)
        else:
            seen.add(name)
            unique_names.append(name)

    # Sort unique names alphabetically
    unique_names.sort()

    # Display official guest list
    print("\n===== OFFICIAL GUEST LIST =====\n")

    for name in unique_names:
        print(name)

    # Display duplicates if any
    if duplicates:

        print("\n===== DUPLICATES FOUND =====\n")

        for name in duplicates:
            print(f"{RED}{name} (Duplicate){RESET}")

    else:
        print("\nNo duplicates found.")


# Run program
if __name__ == "__main__":
    main()