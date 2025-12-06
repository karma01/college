
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


data = {
    "id": [1, 2, 3, 4, 5, 6],
    "name": ["Sam", "Rita", "John", "Mira", "Alex", "Tara"],
    "age": [22, np.nan, 24, 45, 23, np.nan],   # includes NaN & incorrect age 45
    "location": ["Kathmandu", "Pokhara", "Lalitpur", np.nan, "Biratnagar", "Pokhara"],
    "salary": [35000, 28000, np.nan, 50000, 26000, np.nan]
}

df = pd.DataFrame(data)
print("Original DataFrame:")
print(df)


mean_age = df["age"].mean(skipna=True)
median_age = df["age"].median(skipna=True)
mode_age = df["age"].mode()[0]

df_mean = df.copy()
df_mean["age"] = df_mean["age"].fillna(mean_age)

df_median = df.copy()
df_median["age"] = df_median["age"].fillna(median_age)

df_mode = df.copy()
df_mode["age"] = df_mode["age"].fillna(mode_age)

print("\nMean Imputation:\n", df_mean)
print("\nMedian Imputation:\n", df_median)
print("\nMode Imputation:\n", df_mode)


df_clean = df.copy()
df_clean.loc[df_clean["age"] == 45, "age"] = median_age
df_clean["age"] = df_clean["age"].fillna(median_age)

print("\nCleaned DataFrame (Incorrect age replaced):")
print(df_clean)


df_clean["bonus"] = np.where(df_clean["salary"] > 30000,
                             df_clean["salary"] * 0.15,
                             df_clean["salary"] * 0.01)

print("\nBonus Added:")
print(df_clean)


df_clean["location"] = df_clean["location"].str.lower()

print("\nLocation Lowercased:")
print(df_clean)


plt.figure(figsize=(8,5))
plt.bar(df_clean["name"], df_clean["salary"])
plt.xlabel("Name")
plt.ylabel("Salary")
plt.title("Salary by Name")
plt.show()


location_salary = df_clean.groupby("location")["salary"].mean()

plt.figure(figsize=(8,5))
location_salary.plot(kind="bar")
plt.xlabel("Location")
plt.ylabel("Average Salary")
plt.title("Average Salary by Location")
plt.show()
