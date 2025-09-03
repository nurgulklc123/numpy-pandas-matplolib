import numpy as np
import random

#DİZİ VERİLERİNİ DEĞİŞTİRMEK
dizi=np.array(
    [[1,2,3,4,5,6],
     [7,8,9,10,11,12],
     [13,14,15,16,17,18],
     [19,20,21,22,23,24],
     [25,26,27,28,29,30],
     [31,32,33,34,35,36],
     [37,38,39,40,41,42]]
)
print(dizi)
print("-"*100)
dizi1=np.zeros((5,4))
print(dizi1)
print(
    dizi[0,0]
)
dizi[0,0]=35432
print(dizi)
print("-"*100)
dizi[0]=4444
print(dizi)
print("-"*100)
dizi[:4,:]=4444
print(dizi)
print("-"*100)
dizi[:4,3:]=4444
print(dizi)
print("-"*100)
dizi[0]=[5,4,9,1214,5,111111]
print(dizi)
print("-"*100)
