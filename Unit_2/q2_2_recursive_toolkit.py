# Name: Yash Kumar Singh
# Roll Number: RU-25-11630
# Unit: 2
# Question: 2.2

operations = 0


def fibonacci(n, a=0, b=1):
    if n == 0:
        return []
    return [a] + fibonacci(n - 1, b, a + b)


def factorial(n):
    return 1 if n < 2 else n * factorial(n - 1)


def recursive_sum(values, i=0):
    if i == len(values):
        return 0
    return values[i] + recursive_sum(values, i + 1)


def binary_search(values, target, lo=0, hi=None):
    if hi is None:
        hi = len(values) - 1
    if lo > hi:
        return -1
    mid = (lo + hi) // 2
    if values[mid] == target:
        return mid
    if target < values[mid]:
        return binary_search(values, target, lo, mid - 1)
    return binary_search(values, target, mid + 1, hi)


def pipeline(values, discount=10):
    cleaned = list(filter(lambda number: number >= 0, values))
    evens = list(filter(lambda number: number % 2 == 0, cleaned))
    discounted = list(map(lambda number: round(number * (1 - discount / 100), 2), evens))
    squares = list(map(lambda number: number ** 2, evens))
    return cleaned, evens, discounted, squares


def main():
    global operations
    while True:
        print("\n1 Fibonacci  2 Factorial  3 List sum  4 Binary search  5 Pipeline  0 Exit")
        choice = input("Choice: ").strip()
        if choice == "0":
            break
        try:
            if choice in ("1", "2"):
                n = int(input("Enter n (0–100): "))
                if not 0 <= n <= 100:
                    raise ValueError("n must be between 0 and 100")
                result = fibonacci(n) if choice == "1" else factorial(n)
            elif choice in ("3", "4", "5"):
                values = list(map(int, input("Enter space-separated numbers: ").split()))
                if choice == "3":
                    if len(values) > 500:
                        raise ValueError("List must have no more than 500 entries")
                    result = recursive_sum(values)
                elif choice == "4":
                    ordered = sorted(values)
                    target = int(input("Number to find: "))
                    print("Sorted list:", ordered)
                    result = binary_search(ordered, target=target)
                else:
                    cleaned, evens, discounted, squares = pipeline(values, discount=10)
                    result = {"cleaned": cleaned, "evens": evens, "discounted": discounted, "squares": squares}
            else:
                print("Invalid choice.")
                continue
        except ValueError as exc:
            print("Input error:", exc)
            continue
        operations += 1
        print("Result:", result)
        print("Total successful operations:", operations)


if __name__ == "__main__":
    main()
