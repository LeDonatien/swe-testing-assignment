# Testing Strategy

## Overall Approach
My testing strategy relies on ensuring the core mathematical logic is flawless before verifying the user interface interactions. I tested all basic operations and common edge cases (like dividing by zero and handling decimals). I did not test the actual graphical rendering of a UI, as the assignment focus is on logic and application layers. 

## Lecture Concepts Applied

**1. The Testing Pyramid:**
My test suite follows the testing pyramid structure. The base consists of a larger number of fast, isolated Unit Tests (8 tests) that verify the `QuickCalc` class. On top of that, I have a smaller number of Integration Tests (2 tests) that verify how the `CalculatorApp` state machine interacts with the underlying `QuickCalc` logic.

**2. Black-box vs White-box Testing:**
- I used **White-box testing** principles when designing the unit test for division by zero, as I explicitly knew the code would raise a `ValueError` and targeted that specific code path.
- I used **Black-box testing** principles for the integration tests. I treated the `CalculatorApp` as a black box, simply simulating inputs ("5", "+", "3", "=") and asserting the final output ("8"), without worrying about the internal variables during the process.

**3. Regression Testing:**
As this calculator is updated in the future (e.g., adding square roots), this test suite will serve as an automated regression test. By running `pytest` before any new commit, I can instantly verify that the new features haven't broken the existing addition, subtraction, multiplication, or division logic.

## Test Results Summary

| Test Name | Type | Status |
| :--- | :--- | :--- |
| `test_add` | Unit | Pass |
| `test_subtract` | Unit | Pass |
| `test_multiply` | Unit | Pass |
| `test_divide` | Unit | Pass |
| `test_divide_by_zero` | Unit | Pass |
| `test_add_negative_numbers` | Unit | Pass |
| `test_decimal_numbers` | Unit | Pass |
| `test_large_numbers` | Unit | Pass |
| `test_integration_full_interaction` | Integration | Pass |
| `test_integration_clear_resets_display` | Integration | Pass |