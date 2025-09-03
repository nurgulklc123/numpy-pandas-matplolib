import numpy as np
import random
dizi=np.array([1,2,3,4,5,6,7,8])
print(
    dizi[::-1]# pythonda böyle cevriliyor tersine
)
print(
    np.flip(dizi)
)
print("-"*100)
#iki boyutlu olursa
dizi1=np.array([[1,2,3,4],
                [5,6,7,8],
                [9,10,11,12]])
print(
    dizi1[::-1]
)
print("-"*100)
print(
    np.flip(dizi1)
)