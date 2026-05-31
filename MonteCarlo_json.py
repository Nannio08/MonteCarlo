import json
import numpy as np
import matplotlib.pyplot as plt

# json
data = {
    "values": [
        12.5, 8.3, 25.7, 15.2, 9.8, 33.1, 18.4, 7.5, 22.9, 14.6,
        11.2, 27.8, 16.3, 19.5, 8.9, 24.7, 13.1, 31.2, 10.4, 17.8,
        21.5, 9.2, 26.3, 14.9, 12.7, 28.4, 15.8, 19.2, 11.5, 23.6
    ]
}

with open('data.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=4, ensure_ascii=False)

print("data.json file has been created.\n")

with open('data.json', 'r', encoding='utf-8') as f:
    loaded_data = json.load(f)

values = np.array(loaded_data['values'])
print(f"Number of data points: {len(values)}")
print(f"Actual Mean: {np.mean(values):.2f} (10,000 KRW)")
print(f"Actual Standard Deviation: {np.std(values):.2f} (10,000 KRW)\n")

def bootstrap_monte_carlo(data, n_simulations=10000):
    np.random.seed(42)
    means = np.zeros(n_simulations)
    
    for i in range(n_simulations):
        sample = np.random.choice(data, size=len(data), replace=True)
        means[i] = np.mean(sample)
    
    mean_estimate = np.mean(means)
    std_error = np.std(means)
    ci_95 = np.percentile(means, [2.5, 97.5])
    
    return mean_estimate, std_error, ci_95, means

mean_est, se, ci, all_means = bootstrap_monte_carlo(values)

print("=== Monte Carlo Bootstrap Result ===")
print(f"Estimated Mean: {mean_est:.3f} (10,000 KRW)")
print(f"Standard Error: {se:.3f} (10,000 KRW)")
print(f"95% Confidence Interval: [{ci[0]:.2f}, {ci[1]:.2f}] (10,000 KRW)")
print("="*50)

#matplotlib
plt.figure(figsize=(10, 6))
plt.hist(all_means, bins=50, color='skyblue', edgecolor='black', alpha=0.7)
plt.axvline(mean_est, color='red', linestyle='--', linewidth=2, 
            label=f'Estimated Mean: {mean_est:.2f}')
plt.axvline(ci[0], color='green', linestyle=':', linewidth=2)
plt.axvline(ci[1], color='green', linestyle=':', linewidth=2, 
            label='95% Confidence Interval')
plt.title('Monte Carlo Bootstrap')
plt.xlabel('Mean Purchase Amount')
plt.ylabel('Frequency')
plt.legend()
plt.grid(True, alpha=0.3)
plt.show()