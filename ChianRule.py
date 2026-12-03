# ============================================
# 链式法则的直观理解
# ============================================

# 考虑复合函数：y = f(g(x))
# 其中：g(x) = x², f(z) = z³
# 那么：y = (x²)³ = x⁶

def g(x):
    return x ** 2

def f(z):
    return z ** 3

def y(x):
    return f(g(x))

# 手动计算导数（链式法则）：
# dy/dx = df/dz * dz/dx = 3*z² * 2*x = 3*(x²)² * 2*x = 6*x⁵

x = 2.0
z = g(x)  # z = 4
dy_dx_chain = 3 * (z ** 2) * 2 * x  # 链式法则计算
print(f"链式法则计算：dy/dx = {dy_dx_chain}")

# 数值导数验证
def numerical_derivative_y(x, h=1e-6):
    return (y(x + h) - y(x)) / h

dy_dx_numerical = numerical_derivative_y(x)
print(f"数值导数验证：dy/dx ≈ {dy_dx_numerical}")

# 解析解：6*x^5 = 6*32 = 192
print(f"解析解：6 * {x}^5 = {6 * (x ** 5)}")