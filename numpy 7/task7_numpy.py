# Task 7: NumPy
import numpy as np

print("--- 1. Arrays ---")
a = np.array([10, 20, 30, 40, 50])
b = np.array([[1, 2, 3], [4, 5, 6]])
print(a)
print(b)
print("Shape:", b.shape, "Dimensions:", b.ndim)

print("\n--- 2. Indexing and Slicing ---")
print("First:", a[0])
print("Last:", a[-1])
print("Slice:", a[1:4])
print("Row 2, column 3:", b[1, 2])
print("Column 1:", b[:, 0])

print("\n--- 3. Mathematical Operations ---")
print("Add 5:", a + 5)
print("Multiply by 2:", a * 2)
print("Sum:", a.sum())
print("Mean:", a.mean())
print("Max:", a.max(), "Min:", a.min())

print("\n--- 4. Filtering ---")
marks = np.array([35, 80, 62, 28, 91, 55])
print("Passed:", marks[marks >= 35])
print("Above 60:", marks[marks > 60])
print("Even marks:", marks[marks % 2 == 0])
