# Name: Yash Kumar Singh
# Roll Number: RU-25-11630
# Unit: 2
# Question: 2.3

import math
import operator


class NegativeSqrtError(ValueError):
    pass


BINARY = {"+": operator.add, "-": operator.sub, "*": operator.mul,
          "/": operator.truediv, "power": math.pow}
UNARY = {"log": math.log10, "sin": math.sin, "cos": math.cos, "tan": math.tan}


def calculate(operation, a, b=None):
    if operation == "sqrt":
        if a < 0:
            raise NegativeSqrtError("Cannot take the real square root of a negative number.")
        result = math.sqrt(a)
    elif operation in BINARY:
        result = BINARY[operation](a, b)
    elif operation in UNARY:
        result = UNARY[operation](a)
    else:
        raise ValueError("Unknown operation.")
    if not math.isfinite(result):
        raise OverflowError("Result is not finite.")
    return result


def main():
    history = []
    while True:
        print("\n+  -  *  /  power  sqrt  log  sin  cos  tan  history  exit")
        operation = input("Operation (trig uses radians): ").strip().lower()
        if operation == "exit":
            break
        if operation == "history":
            for entry in history:
                print(entry)
            if not history:
                print("No successful calculations yet.")
            continue

        status = "failed"
        try:
            if operation not in BINARY and operation not in UNARY and operation != "sqrt":
                raise ValueError("Unknown operation.")
            a = float(input("First number: "))
            b = float(input("Second number: ")) if operation in BINARY else None
            result = calculate(operation, a, b)
        except NegativeSqrtError as exc:
            print("Square root error:", exc)
        except ZeroDivisionError:
            print("Cannot divide by zero.")
        except OverflowError as exc:
            print("Overflow:", exc)
        except ValueError as exc:
            print("Input/domain error:", exc)
        else:
            history.append({"operation": operation, "a": a, "b": b, "result": result})
            print("Result:", result)
            status = "successful"
        finally:
            print("Audit status:", status)


if __name__ == "__main__":
    main()
