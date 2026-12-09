import pandas as pd
import matplotlib.pyplot as plt
# Load the CSV file
df = pd.read_csv("employees.csv")

# -------------------------------
# 1. Bar Chart - Average Salary per Department
# -------------------------------
avg_salary = df.groupby("department")["salary"].mean()

plt.figure(figsize=(6,4))
bars = plt.bar(avg_salary.index, avg_salary.values)

plt.title("Average Salary per Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")

# Display values on top of bars
for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2,
             height,
             f"{height:.0f}",
             ha="center",
             va="bottom")

plt.savefig("bar_chart.png")
plt.show()


# -------------------------------
# 2. Histogram of Salaries
# -------------------------------
plt.figure(figsize=(6,4))

plt.hist(df["salary"], bins=5)

plt.title("Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Frequency")

plt.savefig("histogram.png")
plt.show()


# -------------------------------
# 3. Scatter Plot - ID vs Salary
# -------------------------------
plt.figure(figsize=(6,4))

departments = df["department"].unique()

for dept in departments:
    data = df[df["department"] == dept]
    plt.scatter(data["id"], data["salary"], label=dept)

plt.title("ID vs Salary")
plt.xlabel("Employee ID")
plt.ylabel("Salary")
plt.legend()
plt.savefig("scatter_plot.png")
plt.show()


# -------------------------------
# 4. Line Chart - Monthly Sales
# -------------------------------
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = [12, 15, 14, 18, 22, 25]

plt.figure(figsize=(6,4))

plt.plot(months, sales, marker="o")

plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Sales")

plt.savefig("line_chart.png")
plt.show()