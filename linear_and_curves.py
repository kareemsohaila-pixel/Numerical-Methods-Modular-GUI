def solve_jacobi(A, b, tol, max_iter):
    n = len(b)
    x = [0.0] * n
    rows = []
    for k in range(1, max_iter + 1):
        x_new = [0.0] * n
        for i in range(n):
            if A[i][i] == 0:
                raise ValueError("Zero on main diagonal!\nيوجد صفر على القطر الرئيسي!")
            s = sum(A[i][j] * x[j] for j in range(n) if j != i)
            x_new[i] = (b[i] - s) / A[i][i]
        ea = max(abs((x_new[i] - x[i]) / (x_new[i] if x_new[i] != 0 else 1)) * 100 for i in range(n))
        rows.append((k, *[f"{val:.5f}" for val in x_new], f"{ea:.5f}%"))
        if ea < tol:
            x = x_new
            break
        x = x_new
    return rows, x

def solve_lagrange(xs, ys, x_target):
    n = len(xs)
    total = 0.0
    for i in range(n):
        term = ys[i]
        for j in range(n):
            if i != j:
                term *= (x_target - xs[j]) / (xs[i] - xs[j])
        total += term
    return total

def solve_newton_interp(xs, ys, x_target):
    n = len(xs)
    coef = [[0.0] * n for _ in range(n)]
    for i in range(n):
        coef[i][0] = ys[i]
    for j in range(1, n):
        for i in range(n - j):
            coef[i][j] = (coef[i + 1][j - 1] - coef[i][j - 1]) / (xs[i + j] - xs[i])
    res = coef[0][0]
    prod = 1.0
    for i in range(1, n):
        prod *= (x_target - xs[i - 1])
        res += coef[0][i] * prod
    return res, coef

def solve_linear_regression(xs, ys):
    n = len(xs)
    sx = sum(xs)
    sy = sum(ys)
    sxy = sum(x * y for x, y in zip(xs, ys))
    sx2 = sum(x * x for x in xs)
    denom = (n * sx2 - sx ** 2)
    if denom == 0:
        raise ValueError("Invalid Data: x values cannot be identical!\nخطأ في البيانات: قيم x متطابقة!")
    a1 = (n * sxy - sx * sy) / denom
    a0 = (sy - a1 * sx) / n
    y_mean = sy / n
    ss_tot = sum((y - y_mean) ** 2 for y in ys)
    ss_res = sum((y - (a0 + a1 * x)) ** 2 for x, y in zip(xs, ys))
    r2 = 1 - (ss_res / ss_tot) if ss_tot != 0 else 1.0
    return a0, a1, r2