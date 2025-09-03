import numpy as np
import random
#FİLTRELEME İŞLEMLERİ
dizi=np.array(
    [[1,2,3,4,5,6],
     [7,8,9,10,11,12],
     [13,14,15,16,17,18],
     [19,20,21,22,23,24],
     [25,26,27,28,29,30],
     [31,32,33,34,35,36],
     [37,38,39,40,41,42]])
print(dizi)
print("-"*100)
print(
    dizi[dizi<7]
)
filtre=(dizi>15)
print(filtre)
print(dizi[filtre])
print("-"*100)
filtre1=(dizi>12) & (dizi<23)
print(filtre1)
print(dizi[filtre1])
print("-"*100)
filtre2=(dizi % 4 ==0)
print(filtre2)
print(dizi[filtre2])
print("-"*100)
filtre3=(dizi>=15) & (dizi<=30) & (dizi %3 == 0)
print(filtre3)
print(dizi[filtre3])
print("-"*100)
filtre4=(dizi>30) | (dizi<5)#5 ten küçük yada 30 dan büyük olanları getir
print(filtre4)
print(dizi[filtre4])