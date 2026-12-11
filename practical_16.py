#Highest marks in each subject
import numpy as np
marks = np.array([
    [78,97,45,34],
    [89,76,15,90],
    [88,78,67,22],
    [12,23,45,67],
    [67,45,99,87]
])
highest = marks.max(axis=0)
print(highest)
#student wise highest marks
high = marks.max(axis = 1)
print(high)