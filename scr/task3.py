import numpy as np
import pandas as pd

import matplotlib
matplotlib.use("TkAgg")

import matplotlib.pyplot as plt



print("\n================ NUMPY =================\n")

marks = np.array([
    [78, 85, 90],
    [65, 70, 75],
    [88, 92, 95],
    [72, 68, 80]
])

print("Marks Array:")
print(marks)

print("\nShape:")
print(marks.shape)

student_avg = np.mean(marks, axis=1)
print("\nStudent Average:")
print(student_avg)

subject_avg = np.mean(marks, axis=0)
print("\nSubject Average:")
print(subject_avg)

grace_marks = marks + 5

print("\nGrace Marks:")
print(grace_marks)

weights = np.array([0.3, 0.3, 0.4])

weighted_scores = np.dot(grace_marks, weights)

print("\nWeighted Scores:")
print(weighted_scores)



print("\n================ LOADING CSV =================\n")

employees = pd.read_csv("employees.csv")
departments = pd.read_csv("departments.csv")

employees.columns = employees.columns.str.strip().str.lower()
departments.columns = departments.columns.str.strip().str.lower()

print("Employee Columns:")
print(employees.columns)

print("\nDepartment Columns:")
print(departments.columns)



print("\n================ INFO =================\n")

employees.info()

print("\n================ DESCRIBE =================\n")

print(employees.describe())

print("\n================ LOC =================\n")

print(employees.loc[0])

print("\n================ ILOC =================\n")

print(employees.iloc[0])

print("\n================ IT DEPARTMENT =================\n")

print(
    employees[
        employees["department"].str.upper() == "IT"
    ]
)



print("\n================ DATA CLEANING =================\n")

print("Missing Values Before:")
print(employees.isnull().sum())

employees["salary"] = pd.to_numeric(
    employees["salary"],
    errors="coerce"
)

median_salary = employees["salary"].median()

employees["salary"] = employees["salary"].fillna(
    median_salary
)

employees = employees.drop_duplicates()

employees["id"] = employees["id"].astype(int)

employees["salary"] = employees["salary"].astype(float)

print("\nMissing Values After:")
print(employees.isnull().sum())

print("\nData Types:")
print(employees.dtypes)



print("\n================ GROUPBY =================\n")

summary = employees.groupby("department").agg(
    headcount=("id", "count"),
    average_salary=("salary", "mean"),
    maximum_salary=("salary", "max")
)

print(summary)



print("\n================ INNER MERGE =================\n")

inner_merge = pd.merge(
    employees,
    departments,
    on="department",
    how="inner"
)

print(inner_merge)

print("\n================ LEFT MERGE =================\n")

left_merge = pd.merge(
    employees,
    departments,
    on="department",
    how="left"
)

print(left_merge)

print("\n================ OUTER MERGE =================\n")

outer_merge = pd.merge(
    employees,
    departments,
    on="department",
    how="outer",
    indicator=True
)

print(outer_merge)

no_employee_department = outer_merge[
    outer_merge["_merge"] == "right_only"
]["department"]

print("\nDepartment With No Employees:")
print(no_employee_department.tolist())


headcount = employees.groupby(
    "department"
)["id"].count()

plt.figure(figsize=(8, 5))

plt.bar(
    headcount.index,
    headcount.values,
    color="skyblue"
)

plt.title("Employee Headcount By Department")
plt.xlabel("Department")
plt.ylabel("Employees")

plt.grid(axis="y")

plt.tight_layout()

plt.savefig("bar_chart.png")

plt.show()



plt.figure(figsize=(8, 5))

plt.hist(
    employees["salary"],
    bins=5,
    color="orange",
    edgecolor="black"
)

plt.title("Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Frequency")

plt.grid()

plt.tight_layout()

plt.savefig("histogram.png")

plt.show()



plt.figure(figsize=(8, 5))

plt.scatter(
    employees["id"],
    employees["salary"],
    color="green",
    s=100
)

plt.title("Employee ID vs Salary")
plt.xlabel("ID")
plt.ylabel("Salary")

plt.grid()

plt.tight_layout()

plt.savefig("scatter_plot.png")

plt.show()



sorted_data = employees.sort_values("id")

plt.figure(figsize=(8, 5))

plt.plot(
    sorted_data["id"],
    sorted_data["salary"],
    marker="o",
    color="red"
)

plt.title("Salary Trend")
plt.xlabel("Employee ID")
plt.ylabel("Salary")

plt.grid()

plt.tight_layout()

plt.savefig("line_chart.png")

plt.show()



print("\n================ FINAL RESULTS =================\n")

print("Student Average:")
print(student_avg)

print("\nSubject Average:")
print(subject_avg)

print("\nDepartment Summary:")
print(summary)

print("\nHeadcount:")

for dept, count in headcount.items():
    print(f"{dept}: {count}")

print("\nDepartment With No Employees:")
print(no_employee_department.tolist())

print("\nGenerated Files:")
print("bar_chart.png")
print("histogram.png")
print("scatter_plot.png")
print("line_chart.png")