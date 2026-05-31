import numpy as np
from scipy.integrate import quad

def monte_carlo_integral(func, a, b, n=100000):
    x = np.random.uniform(a, b, n)
    return (b - a) * np.mean(func(x))

# 예시 함수: f(x) = sin(x) + 0.5 x²  (0 ~ π)
def f(x):
    return np.sin(x) + 0.5 * x**2

mc_result = monte_carlo_integral(f, 0, np.pi, 100000)
exact, _ = quad(f, 0, np.pi)

print(f"Monte Carlo 근사값: {mc_result:.6f}")
print(f"정확한 값 (quad): {exact:.6f}")