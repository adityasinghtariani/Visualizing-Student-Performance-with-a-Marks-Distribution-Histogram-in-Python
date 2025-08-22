# pip install matplotlib pandas

import matplotlib.pyplot as plt
import pandas as pd

marks = [45, 56, 78, 88, 34, 60, 71, 49, 53, 67, 95, 100, 37, 43, 80]

marks_series = pd.Series(marks)

bins = [0,10,20,30,40,50,60,70,80,90,100]

plt.figure(figsize=(8,6))
plt.hist(marks_series, bins=bins, edgecolor='black')

plt.xlabel("Marks Range")
plt.ylabel("Number of Students")
plt.title("Distribution of Student Marks")
plt.grid(axis='y', linestyle='--', alpha=0.7)

plt.savefig("student_marks_histogram.png")
plt.show()
