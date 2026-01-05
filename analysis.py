import pandas as pd
import matplotlib.pyplot as plt

# Load operations data
df = pd.read_csv("data/operations.csv")

# Convert date column
df["date"] = pd.to_datetime(df["date"])

# Create efficiency metric
df["tasks_per_hour"] = df["tasks_completed"] / df["hours_worked"]

# Overall efficiency
average_efficiency = df["tasks_per_hour"].mean()

# Efficiency by department
efficiency_by_department = df.groupby("department")["tasks_per_hour"].mean()
efficiency_by_department = efficiency_by_department.sort_values(ascending=False)


print(f"Average Tasks per Hour: {average_efficiency:.2f}")
print("\nEfficiency by Department:")
print(efficiency_by_department)

# Plot efficiency by department
efficiency_by_department.plot(
    kind="bar",
    title="Operational Efficiency by Department (Tasks per Hour)",
    ylabel="Tasks per Hour",
    xlabel="Department",
    rot=45
)

plt.tight_layout()
plt.show()

plt.tight_layout()
plt.show()
