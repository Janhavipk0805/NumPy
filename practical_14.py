# Students at risk
import numpy as np
marks = np.array([
    [78,97,45,34],
    [89,76,15,90],
    [88,78,67,22],
    [12,23,45,67],
    [67,45,99,87]
])
# print(marks)
students = np.array(["Sneha", "Harshit", "Reva", "Ketan", "Swara"])
stud_avg = marks.mean(axis = 1)
at_risk = students[stud_avg<50]
print(at_risk)