# LAB 2: STUDENT DATA PROCESSING & REPORTING SYSTEM

import numpy as np
import pandas as pd


# -----------------------------------
# 1. PYTHON COLLECTIONS
# -----------------------------------

students = [
    {"ID": 101, "Name": "Rahul", "Age": 20,
     "Marks": 85, "Department": "CS"},

    {"ID": 102, "Name": "Priya", "Age": 21,
     "Marks": 92, "Department": "IT"},

    {"ID": 103, "Name": "Aman", "Age": 19,
     "Marks": 76, "Department": "CS"},

    {"ID": 104, "Name": "Neha", "Age": 20,
     "Marks": 88, "Department": "IT"},

    {"ID": 105, "Name": "Rohan", "Age": 22,
     "Marks": 65, "Department": "CS"},

    {"ID": 106, "Name": "Simran", "Age": 21,
     "Marks": 95, "Department": "IT"},

    {"ID": 107, "Name": "Karan", "Age": 20,
     "Marks": 72, "Department": "CS"},

    {"ID": 108, "Name": "Anjali", "Age": 19,
     "Marks": 90, "Department": "IT"},

    {"ID": 109, "Name": "Vikas", "Age": 22,
     "Marks": 55, "Department": "CS"},

    {"ID": 110, "Name": "Pooja", "Age": 20,
     "Marks": 82, "Department": "IT"}
]


# Tuple
departments = ("CS", "IT", "Mechanical")

# Set
unique_departments = set(departments)

# Dictionary
college = {
    "Name": "ABC College",
    "Location": "India",
    "Total_Students": len(students)
}


# -----------------------------------
# 2. DISPLAY STUDENT DATA
# -----------------------------------

def display_students():

    print("\n--- STUDENT RECORDS ---")

    df = pd.DataFrame(students)

    print(df.to_string(index=False))


# -----------------------------------
# 3. NUMPY NUMERICAL PROCESSING
# -----------------------------------

def numpy_analysis():

    print("\n--- NUMPY ANALYSIS ---")

    marks = np.array(
        [student["Marks"] for student in students]
    )

    print("Marks:", marks)

    print("Total Marks:", np.sum(marks))

    print("Average Marks:", np.mean(marks))

    print("Highest Marks:", np.max(marks))

    print("Lowest Marks:", np.min(marks))

    print("Standard Deviation:", np.std(marks))

    print("Students scoring above 80:",
          np.sum(marks > 80))


# -----------------------------------
# 4. PANDAS SERIES AND DATAFRAME
# -----------------------------------

def pandas_analysis():

    print("\n--- PANDAS ANALYSIS ---")

    df = pd.DataFrame(students)

    series = df["Marks"]

    print("\nMarks Series:")
    print(series)

    print("\nComplete DataFrame:")
    print(df)


# -----------------------------------
# 5. FILTERING STUDENT DATA
# -----------------------------------

def filter_students():

    print("\n--- STUDENTS WITH MARKS ABOVE 80 ---")

    df = pd.DataFrame(students)

    filtered = df[df["Marks"] > 80]

    print(filtered.to_string(index=False))


# -----------------------------------
# 6. SORTING STUDENT DATA
# -----------------------------------

def sort_students():

    print("\n--- SORTED STUDENT RECORDS ---")

    df = pd.DataFrame(students)

    sorted_df = df.sort_values(
        by="Marks",
        ascending=False
    )

    print(sorted_df.to_string(index=False))


# -----------------------------------
# 7. GROUPING AND SUMMARIZATION
# -----------------------------------

def group_students():

    print("\n--- DEPARTMENT WISE ANALYSIS ---")

    df = pd.DataFrame(students)

    result = df.groupby("Department")["Marks"].agg(
        ["count", "mean", "max", "min"]
    )

    print(result)


# -----------------------------------
# 8. FREQUENCY ANALYSIS
# -----------------------------------

def frequency_analysis():

    print("\n--- FREQUENCY ANALYSIS ---")

    df = pd.DataFrame(students)

    print("\nDepartment Frequency:")
    print(df["Department"].value_counts())

    print("\nAge Frequency:")
    print(df["Age"].value_counts())


# -----------------------------------
# 9. MISSING VALUES AND DUPLICATES
# -----------------------------------

def data_cleaning():

    print("\n--- DATA CLEANING ---")

    # Creating sample dataset
    data = {
        "Name": ["Rahul", "Priya", "Aman",
                 "Rahul", "Neha"],

        "Marks": [85, 92, np.nan, 85, 88],

        "Department": ["CS", "IT", "CS",
                       "CS", None]
    }

    df = pd.DataFrame(data)

    print("\nOriginal Data:")
    print(df)

    print("\nMissing Values:")
    print(df.isnull().sum())

    # Fill missing marks with average
    df["Marks"] = df["Marks"].fillna(
        df["Marks"].mean()
    )

    # Fill missing department
    df["Department"] = df["Department"].fillna(
        "Unknown"
    )

    # Remove duplicate records
    df = df.drop_duplicates()

    print("\nCleaned Data:")
    print(df.to_string(index=False))


# -----------------------------------
# 10. ANALYTICAL REPORT
# -----------------------------------

def generate_report():

    print("\n========== STUDENT ANALYTICAL REPORT ==========")

    df = pd.DataFrame(students)

    print("\nTotal Students:", len(df))

    print("Average Marks:", round(df["Marks"].mean(), 2))

    print("Highest Marks:", df["Marks"].max())

    print("Lowest Marks:", df["Marks"].min())

    print("Total Departments:",
          df["Department"].nunique())

    print("\nDepartment Wise Average Marks:")

    print(
        df.groupby("Department")["Marks"].mean()
    )

    print("\nTop 3 Students:")

    print(
        df.nlargest(3, "Marks")[
            ["Name", "Marks", "Department"]
        ].to_string(index=False)
    )

    print("\nPass Students (Marks >= 40):",
          len(df[df["Marks"] >= 40]))

    print("\nFail Students (Marks < 40):",
          len(df[df["Marks"] < 40]))

    print("\n========== REPORT COMPLETED ==========")


# -----------------------------------
# 11. MAIN MENU
# -----------------------------------

def main():

    while True:

        print("\n======================================")
        print(" STUDENT DATA PROCESSING SYSTEM ")
        print("======================================")

        print("1. Display Student Records")
        print("2. NumPy Numerical Analysis")
        print("3. Pandas Series and DataFrame")
        print("4. Filter Students")
        print("5. Sort Students")
        print("6. Group Students")
        print("7. Frequency Analysis")
        print("8. Data Cleaning")
        print("9. Generate Analytical Report")
        print("10. Exit")

        try:

            choice = int(input("\nEnter Your Choice: "))

            if choice == 1:
                display_students()

            elif choice == 2:
                numpy_analysis()

            elif choice == 3:
                pandas_analysis()

            elif choice == 4:
                filter_students()

            elif choice == 5:
                sort_students()

            elif choice == 6:
                group_students()

            elif choice == 7:
                frequency_analysis()

            elif choice == 8:
                data_cleaning()

            elif choice == 9:
                generate_report()

            elif choice == 10:
                print("Thank You! Program Ended.")
                break

            else:
                print("Invalid Choice! Try Again.")

        except ValueError:
            print("Please Enter a Valid Number.")

main()