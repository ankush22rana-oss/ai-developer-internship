# Task 8: Pandas
import pandas as pd

# Create a sample CSV file (blank values are missing data)
with open("students.csv", "w") as file:
    file.write("name,course,marks,city\n"
               "Asha,AI,85,Surat\n"
               "Ravi,Python,,Rajkot\n"
               "Meena,AI,91,\n"
               "Kiran,ML,28,Vadodara\n"
               "Neel,Python,67,Surat\n")

print("--- 1. Read CSV ---")
df = pd.read_csv("students.csv")
print(df)
print("Rows and columns:", df.shape)

print("\n--- 2. Filter Data ---")
print(df[df["marks"] > 60])
print(df[df["course"] == "AI"])

print("\n--- 3. Manage Columns and Rows ---")
print(df[["name", "marks"]])
df["passed"] = df["marks"] >= 35
df.loc[len(df)] = ["Pooja", "ML", 74, "Anand", True]
df = df.drop(columns=["passed"])
df = df.drop(index=3)          # remove Kiran
print(df)

print("\n--- 4. Handle Missing Values ---")
print(df.isnull().sum())
df["marks"] = df["marks"].fillna(df["marks"].mean())
df["city"] = df["city"].fillna("Unknown")
print(df)
df.to_csv("students_clean.csv", index=False)
print("Clean data saved")
