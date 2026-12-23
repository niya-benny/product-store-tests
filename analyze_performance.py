
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Locate the CSV file
project_dir = Path(__file__).resolve().parent
csv_path = project_dir / "data" / "performance_results.csv"

# Read performance results
df = pd.read_csv(csv_path)

# Calculate performance metrics
median_time = df["Load_Time_ms"].median()
p95_time = df["Load_Time_ms"].quantile(0.95)
average_time = df["Load_Time_ms"].mean()
minimum_time = df["Load_Time_ms"].min()
maximum_time = df["Load_Time_ms"].max()

# Display results
print("\nPerformance Analysis")
print("--------------------")
print(f"Average Load Time : {average_time:.2f} ms")
print(f"Median Load Time  : {median_time:.2f} ms")
print(f"95th Percentile   : {p95_time:.2f} ms")
print(f"Minimum Load Time : {minimum_time:.2f} ms")
print(f"Maximum Load Time : {maximum_time:.2f} ms")

# Plot distribution of load times
plt.figure(figsize=(10, 6))

plt.hist(
    df["Load_Time_ms"],
    bins=8,
    edgecolor="black"
)

plt.title("Product Page Load Time Distribution")
plt.xlabel("Load Time (milliseconds)")
plt.ylabel("Frequency")

plt.tight_layout()

# Save graph
output_path = (
    project_dir / "data" / "performance_distribution.png"
)

plt.savefig(output_path, dpi=300)
plt.show()

print(f"\nGraph saved to: {output_path}")
