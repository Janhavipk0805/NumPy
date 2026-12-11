# Array creation function
import numpy as np
marks = np.array([
    [78,85,94,82],
    [89,45,96,79],
    [63,65,68,69],
    [56,58,71,63],
])

print(np.zeros((3,3))) # 3 rows and 3 columns using zero
print(np.ones((2,5))) # 2 rows and 5 columns using 1
print(np.arange(1,16)) # array range from 1 to 15
print(np.linspace(0,100,5)) # from 0 to 100 this divides into 5 parts