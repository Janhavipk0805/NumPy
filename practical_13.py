# Subject performance average
import numpy as np
marks = np.array([
    [78,97,45,34],
    [89,76,15,90],
    [88,78,67,22],
    [12,23,45,67],
    [67,45,99,87]
])
print(marks)
sub_avg = marks.mean(axis = 0)
print(sub_avg)