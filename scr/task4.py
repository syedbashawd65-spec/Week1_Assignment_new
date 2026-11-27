import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import timeit


df = pd.read_csv("sales.csv")


print("Dataset Shape:", df.shape)

print("\nFirst 5 Rows")
print(df.head())

print("\nData Types")
print(df.dtypes)

print("\nMissing Values")
print(df.isnull().sum())

print("\nStatistical Summary")
print(df.describe())


execution_time = timeit.timeit(
    lambda: df["Sales"].mean(),
    number=10000
)

print("\nExecution Time:", execution_time)


total_sales = df["Sales"].sum()
print("\nTotal Sales:", total_sales)


average_sales = df["Sales"].mean()
print("Average Sales:", average_sales)


city_sales = df.groupby("City")["Sales"].sum()

print("\nSales By City")
print(city_sales)


month_sales = df.groupby("Month")["Sales"].sum()

print("\nSales By Month")
print(month_sales)


highest_city = city_sales.idxmax()
highest_sales = city_sales.max()

print("\nHighest Sales City:", highest_city)
print("Highest Sales:", highest_sales)


plt.figure(figsize=(8,5))
city_sales.plot(kind="bar", color="skyblue")
plt.title("Sales By City")
plt.xlabel("City")
plt.ylabel("Sales")
plt.tight_layout()
plt.show()


plt.figure(figsize=(8,5))
month_sales.plot(marker="o")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.grid(True)
plt.tight_layout()
plt.show()


plt.figure(figsize=(8,5))
plt.hist(df["Sales"], bins=5, color="orange")
plt.title("Sales Distribution")
plt.xlabel("Sales")
plt.ylabel("Frequency")
plt.tight_layout()
plt.show()


plt.figure(figsize=(8,5))
sns.boxplot(x=df["Sales"])
plt.title("Sales Boxplot")
plt.tight_layout()
plt.show()


print("\n===== FINDINGS =====")
print("1. Chennai has the highest sales.")
print("2. Sales increased over the months.")
print("3. Delhi is the second highest contributor.")
print("4. Average sales are above 15,000.")
print("5. Chennai appears most frequently in the dataset.")
