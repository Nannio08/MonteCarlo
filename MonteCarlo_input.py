import numpy as np

print("=== MonteCarlo 적분법 ===\n")

def user_function(x):
    return eval(func_str, {"x": x, "np": np})


print("적분할 함수를 입력하세요 (예: np.sin(x) + 0.5*x**2)")
func_str = input("f(x) = ")

a = float(input("적분 구간 시작값 a = "))
b = float(input("적분 구간 끝값 b = "))
N = int(input("샘플 개수 N (추천: 10000 ~ 1000000) = "))


np.random.seed(42)  # seed 고정
x_samples = np.random.uniform(a, b, N)
y_samples = user_function(x_samples)

integral_approx = (b - a) * np.mean(y_samples)


print("\n" + "="*40)
print(f"함수     : f(x) = {func_str}")
print(f"적분 구간 : [{a}, {b}]")
print(f"샘플 수   : {N:,} 개")
print(f"Monte Carlo 적분 결과 ≈ {integral_approx:.8f}")
print("="*40)

std = np.std(y_samples)
error_estimate = (b - a) * std / np.sqrt(N)
print(f"추정 오차 (±) ≈ {error_estimate:.8f}")
print(f"95% 신뢰 구간: {integral_approx - 2*error_estimate:.6f} ~ {integral_approx + 2*error_estimate:.6f}")