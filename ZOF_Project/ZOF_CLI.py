# ZOF_CLI.py
# All six root-finding methods implemented
# Each method returns the root (or an error message) and iteration details

def evaluate_polynomial(coeffs, x):
    """Evaluate a polynomial at x."""
    return sum(c * x**i for i, c in enumerate(reversed(coeffs)))

# 1. Bisection Method
def bisection_method(coeffs, a, b, tol, max_iter):
    if evaluate_polynomial(coeffs, a) * evaluate_polynomial(coeffs, b) >= 0:
        return "Bisection method fails: f(a) and f(b) must have opposite signs."

    for i in range(1, max_iter + 1):
        c = (a + b) / 2
        f_c = evaluate_polynomial(coeffs, c)
        if f_c == 0 or (b - a)/2 < tol:
            return c
        if evaluate_polynomial(coeffs, a) * f_c < 0:
            b = c
        else:
            a = c
    return (a + b) / 2

# 2. Regula Falsi (False Position) Method
def regula_falsi_method(coeffs, a, b, tol, max_iter):
    f_a = evaluate_polynomial(coeffs, a)
    f_b = evaluate_polynomial(coeffs, b)
    if f_a * f_b >= 0:
        return "Regula Falsi fails: f(a) and f(b) must have opposite signs."

    for i in range(max_iter):
        c = (a*f_b - b*f_a) / (f_b - f_a)
        f_c = evaluate_polynomial(coeffs, c)
        if abs(f_c) < tol:
            return c
        if f_a * f_c < 0:
            b = c
            f_b = f_c
        else:
            a = c
            f_a = f_c
    return (a*f_b - b*f_a) / (f_b - f_a)

# 3. Secant Method
def secant_method(coeffs, x0, x1, tol, max_iter):
    for i in range(max_iter):
        f_x0 = evaluate_polynomial(coeffs, x0)
        f_x1 = evaluate_polynomial(coeffs, x1)
        if f_x1 - f_x0 == 0:
            return "Secant method fails: Division by zero."
        x2 = x1 - f_x1 * (x1 - x0) / (f_x1 - f_x0)
        if abs(x2 - x1) < tol:
            return x2
        x0, x1 = x1, x2
    return x1

# 4. Newton-Raphson Method
def derivative_polynomial(coeffs):
    """Return coefficients of the derivative of the polynomial."""
    n = len(coeffs)
    deriv = [coeffs[i] * (n - i - 1) for i in range(n-1)]
    return deriv

def newton_raphson_method(coeffs, x0, tol, max_iter):
    deriv = derivative_polynomial(coeffs)
    for i in range(max_iter):
        f_x0 = evaluate_polynomial(coeffs, x0)
        f_prime_x0 = evaluate_polynomial(deriv, x0)
        if f_prime_x0 == 0:
            return "Newton-Raphson fails: Derivative is zero."
        x1 = x0 - f_x0 / f_prime_x0
        if abs(x1 - x0) < tol:
            return x1
        x0 = x1
    return x0

# 5. Fixed Point Iteration Method
def fixed_point_method(g, x0, tol, max_iter):
    """g is a function for fixed-point iteration: x = g(x)"""
    for i in range(max_iter):
        x1 = g(x0)
        if abs(x1 - x0) < tol:
            return x1
        x0 = x1
    return x0

# 6. Modified Secant Method
def modified_secant_method(coeffs, x0, delta, tol, max_iter):
    for i in range(max_iter):
        f_x0 = evaluate_polynomial(coeffs, x0)
        f_x0_delta = evaluate_polynomial(coeffs, x0 + delta*x0)
        if f_x0_delta - f_x0 == 0:
            return "Modified Secant fails: Division by zero."
        x1 = x0 - f_x0 * delta * x0 / (f_x0_delta - f_x0)
        if abs(x1 - x0) < tol:
            return x1
        x0 = x1
    return x0
