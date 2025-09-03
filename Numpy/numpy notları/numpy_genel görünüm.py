import numpy as np
matrix=[[1,2,3,],
        [4,5,6,],
        [7,8,9,]]
dizi=np.array(matrix)
print(dizi)
print(
        [list(eleman) for eleman in dizi]
)

matrix3=[ #bu 3 boyutlu bir matrix oldu
        [[1,5],[5,4]],
        [[6,8],[8,7]]
]
print(matrix3)