import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

#load the tips dataset
tips= sns.load_dataset('tips')
print(tips)

# 1. Extract total bill and tip as NumPy arrays.

total_bill = tips["total_bill"].to_numpy()
tip = tips["tip"].to_numpy()

print("NumPy Array: Total bill ",total_bill[:10])
print("NumPy Array: tip",tip[:10])

# 2. Detect missing values in tip and total bills.

missing_total_bill=tips["total_bill"].isna().sum()
missing_tip=tips['tip'].isna().sum()

print("\nMissing total_bill values: ",missing_total_bill)
print("Missing tip values: ",missing_tip)


# 3. Fill missing tip with the median.

median_tip = tips["tip"].median()

tips["tip"] = tips["tip"].fillna(median_tip)

print("\nMedian tip:",median_tip)
print("Missing tip values after filling: ",tips['tip'].isna().sum())

# 4. Rank customers by tip percentage

tips["tip_percent"] = (tips["tip"] / tips["total_bill"]) * 100

tips["rank"] = tips["tip_percent"].rank(ascending=False)

print("Top 5 ranked customers by tip percentage:")
print(tips[["total_bill", "tip", "tip_percent", "rank"]].head())

# 5.
plt.figure(figsize=(8,6))
plt.scatter(tips["total_bill"], tips["tip"])
plt.xlabel("Total Bill ($)")
plt.ylabel("Tip ($)")
plt.title("Total Bill vs Tip")
plt.grid(True)
plt.show()