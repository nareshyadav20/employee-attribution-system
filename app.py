import pandas as pd
import matplotlib.pyplot as plt

# -------------------------------
# 1. Load CSV File
# -------------------------------
file_path = "C:/Users/nares/Downloads/employee_attrition_data.csv"   # change if needed
df = pd.read_csv(file_path)

# -------------------------------
# 2. Display basic info
# -------------------------------
print("First 5 rows of dataset:")
print(df.head())

print("\nColumn Names:")
print(df.columns)

# -------------------------------
# 3. BAR CHART (Categorical Data)
# -------------------------------
if 'Attrition' in df.columns:
    df['Attrition'].value_counts().plot(kind='bar')
    plt.title("Attrition Count")
    plt.xlabel("Attrition")
    plt.ylabel("Count")
    plt.show()

# -------------------------------
# 4. PIE CHART
# -------------------------------
if 'Attrition' in df.columns:
    df['Attrition'].value_counts().plot(
        kind='pie',
        autopct='%1.1f%%',
        startangle=90
    )
    plt.title("Attrition Percentage")
    plt.ylabel("")
    plt.show()

# -------------------------------
# 5. LINE GRAPH (Numeric Column)
# -------------------------------
if 'MonthlyIncome' in df.columns:
    plt.plot(df['MonthlyIncome'])
    plt.title("Monthly Income Trend")
    plt.xlabel("Employee Index")
    plt.ylabel("Monthly Income")
    plt.show()

# -------------------------------
# 6. HISTOGRAM
# -------------------------------
if 'Age' in df.columns:
    plt.hist(df['Age'], bins=10)
    plt.title("Age Distribution")
    plt.xlabel("Age")
    plt.ylabel("Frequency")
    plt.show()

# -------------------------------
# 7. BOX PLOT
# -------------------------------
if 'MonthlyIncome' in df.columns:
    plt.boxplot(df['MonthlyIncome'])
    plt.title("Monthly Income Box Plot")
    plt.ylabel("Monthly Income")
    plt.show()

# -------------------------------
# 8. SCATTER PLOT
# -------------------------------
if 'Age' in df.columns and 'MonthlyIncome' in df.columns:
    plt.scatter(df['Age'], df['MonthlyIncome'])
    plt.title("Age vs Monthly Income")
    plt.xlabel("Age")
    plt.ylabel("Monthly Income")
    plt.show()

print("\nGraphs generated successfully!")
