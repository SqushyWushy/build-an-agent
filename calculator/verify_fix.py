from pkg.calculator import Calculator

calculator = Calculator()

# The bug case: 3 + 7 * 2 should be 17, not 20
result = calculator.evaluate("3 + 7 * 2")
print(f"3 + 7 * 2 = {result}")
assert result == 17, f"Expected 17, got {result}"

# Additional checks
assert calculator.evaluate("3 * 4 + 5") == 17
assert calculator.evaluate("2 * 3 - 8 / 2 + 5") == 7
assert calculator.evaluate("10 - 4") == 6
assert calculator.evaluate("10 / 2") == 5

print("All checks passed!")
