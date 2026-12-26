# Task 5: File and Exception Handling
import csv

print("\n--- 1. Write TXT ---")
with open("notes.txt", "w") as file:
    file.write("Python File Handling\n")
    file.write("Internship: AI Developer\n")
print("File written")

print("\n--- 2. Read TXT ---")
with open("notes.txt", "r") as file:
    print(file.read())

print("\n--- 3. Append TXT ---")
with open("notes.txt", "a") as file:
    file.write("Task 5 completed\n")

with open("notes.txt") as file:
    for line in file:
        print(line.strip())

print("\n--- 4. Write CSV ---")
rows = [["name", "course", "marks"],
        ["Asha", "AI", 85],
        ["Ravi", "Python", 72],
        ["Meena", "ML", 91]]

with open("students.csv", "w", newline="") as file:
    csv.writer(file).writerows(rows)
print("CSV written")

print("\n--- 5. Read CSV ---")
with open("students.csv", newline="") as file:
    for row in csv.DictReader(file):
        print(row["name"], row["course"], row["marks"])

print("\n--- 6. Exception Handling ---")
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Cannot divide by zero")

try:
    number = int("abc")
except ValueError:
    print("Invalid number")

print("\n--- 7. File Errors ---")
try:
    file = open("missing.txt")
except FileNotFoundError:
    print("File not found")
else:
    print(file.read())
    file.close()
finally:
    print("Program finished")
