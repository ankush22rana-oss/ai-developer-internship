# Task 9: Data Visualization
import matplotlib.pyplot as plt

# Sample data
courses = ["Python", "AI", "ML", "Web"]
students = [40, 30, 20, 10]
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
admissions = [12, 18, 15, 25, 30, 28]

# Bar chart
plt.figure()
plt.bar(courses, students, color="skyblue")
plt.title("Students per Course")
plt.xlabel("Course")
plt.ylabel("Students")
plt.savefig("bar_chart.png")
plt.show()

# Pie chart
plt.figure()
plt.pie(students, labels=courses, autopct="%1.0f%%")
plt.title("Course Share")
plt.savefig("pie_chart.png")
plt.show()

# Line graph
plt.figure()
plt.plot(months, admissions, marker="o")
plt.title("Monthly Admissions")
plt.xlabel("Month")
plt.ylabel("Admissions")
plt.grid(True)
plt.savefig("line_graph.png")
plt.show()

print("3 charts created and saved")
