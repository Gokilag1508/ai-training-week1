import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Page title
st.title("Employee Data Analysis Dashboard")

# Load dataset
df = pd.read_csv("clean_data.csv")

st.write("This dashboard displays employee data visualisations.")

# Chart 1: Salary Distribution

st.header("Salary Distribution")

fig, ax = plt.subplots(figsize=(8, 4))

ax.hist(df["Salary"], bins=10)

ax.set_title("Salary Distribution of Employees")
ax.set_xlabel("Salary (USD)")
ax.set_ylabel("Number of Employees")

st.pyplot(fig)


# Chart 2: Age vs Salary

st.header("Age vs Salary Relationship")

fig, ax = plt.subplots(figsize=(8, 4))

ax.scatter(df["Age"], df["Salary"])

ax.set_title("Relationship Between Age and Salary")
ax.set_xlabel("Age")
ax.set_ylabel("Salary (USD)")

st.pyplot(fig)