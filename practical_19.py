import numpy as np
marks = np.array([
    [78,97,45,34],
    [89,76,15,90],
    [88,78,67,22],
    [12,23,45,67],
    [67,45,99,87]
])
updated_marks = np.clip(marks + 5,0,100)
print("Original marks:",marks,"\nUpdated marks:",updated_marks)