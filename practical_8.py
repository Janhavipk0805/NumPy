# understand array properties
import numpy as np
marks = np.array([
    [78,85,94,82],
    [89,45,96,79],
    [63,65,68,69],
    [56,58,71,63],
])
# print(marks)
print(marks.ndim) # ndim returns dimensions there are 2D columns and rows
print(marks.shape) # 4 rows and columns
print(marks.size) #how many elements in marks
print(marks.dtype) #it gives datatype
