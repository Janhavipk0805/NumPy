# Axis operations
import numpy as np
marks = np.array([
    [78,85,94,82],
    [89,45,96,79],
    [63,65,68,69],
    [56,58,71,63],
])

print(marks)
print(marks.mean(axis = 0)) #subject wise average
print(marks.mean(axis = 1))
