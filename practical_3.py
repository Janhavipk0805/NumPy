# Indexing and slicing
import numpy as np
marks = np.array([
    [78,85,94,82],
    [89,45,96,79],
    [63,65,68,69],
    [56,58,71,63],
])
print(marks[0]) # marks of first student
print(marks[:,0]) # marks of first subject
print(marks[1,2]) # marks of second student , third subject
print(marks[0:2,:]) # marks of first two students