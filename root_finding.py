import math

def make_func(expr_str):
    expr = expr_str.replace("^", "**")
    allowed = {
        "sin": math.sin, "cos": math.cos, "tan": math.tan,
        "exp": math.exp, "log": math.log, "log10": math.log10,
        "sqrt": math.sqrt, "pi": math.pi, "e": math.e, "abs": abs
    }
    return lambda x: eval(expr, {"__builtins__": None}, {**allowed, "x": x})

def numerical_derivative(f, x, h=1e-7):
    return (f(x + h) - f(x - h)) / (2 * h)

def solve_bisection(f, a, b, tol, max_iter):
    if f(a) * f(b) >= 0:
        raise ValueError("Condition failed: f(a) and f(b) must have opposite signs!\nالشرط غير متحقق: يجب أن تكون إشارة f(a) و f(b) مختلفتين!")
    rows = []
    xr_old = a
    for i in range(1, max_iter + 1):
        xr = (a + b) / 2.0
        ea = abs((xr - xr_old) / xr) * 100 if i > 1 and xr != 0 else 100.0
        rows.append((i, f"{a:.5f}", f"{b:.5f}", f"{xr:.6f}", f"{f(xr):.6f}", f"{ea:.5f}%"))
        if abs(f(xr)) < 1e-12 or (i > 1 and ea < tol):
            break
        if f(a) * f(xr) < 0:
            b = xr
        else:
            a = xr
        xr_old = xr
    return rows, xr

def solve_newton(f, x0, tol, max_iter):
    rows = []
    x = x0
    for i in range(1, max_iter + 1):
        fx = f(x)
        dfx = numerical_derivative(f, x)
        if abs(dfx) < 1e-14:
            raise ValueError("Derivative is zero! Choose a different initial guess x0.\nالمشتقة تساوي صفر! اختر نقطة بداية x0 مختلفة.")
        x_new = x - (fx / dfx)
        ea = abs((x_new - x) / x_new) * 100 if x_new != 0 else 0.0
        rows.append((i, f"{x:.6f}", f"{fx:.6f}", f"{dfx:.6f}", f"{x_new:.6f}", f"{ea:.5f}%"))
        if ea < tol:
            x = x_new
            break
        x = x_new
    return rows, x

def solve_secant(f, x0, x1, tol, max_iter):
    rows = []
    for i in range(1, max_iter + 1):
        f0, f1 = f(x0), f(x1)
        if abs(f1 - f0) < 1e-14:
            raise ValueError("Division by zero occurred!\nحدثت قسمة على صفر!")
        x2 = x1 - (f1 * (x1 - x0)) / (f1 - f0)
        ea = abs((x2 - x1) / x2) * 100 if x2 != 0 else 0.0
        rows.append((i, f"{x0:.5f}", f"{x1:.5f}", f"{x2:.6f}", f"{f(x2):.6f}", f"{ea:.5f}%"))
        if ea < tol:
            x1 = x2
            break
        x0, x1 = x1, x2
    return rows, x1