#Student wise average
import numpy as np
marks = np.array([
    [78,97,45,34],
    [89,76,15,90],
    [88,78,67,22],
    [12,23,45,67],
    [67,45,99,87]
])
print(marks)
stud_avg = marks.mean(axis = 1)
print(stud_avg)