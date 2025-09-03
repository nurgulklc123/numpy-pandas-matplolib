import numpy as np
import random
#TEMEL MATEMATİKSEL İŞLEMLER
#matematiksel işlemlerde eleman sayıları olmalı
dizi1=np.array([1,2])
dizi2=np.array([4,5])
print(dizi1)
print(dizi2)
print("-"*100)
print(
    dizi1+1#dizi birin bütün elemanına bir ekledi
)
print("-"*100)
print(
    dizi2*5
)
print("-"*100)
print(
    dizi1+[10,20]
)
print("-"*100)
print(
    dizi2-[10,20]
)
print("-"*100)
print(
    dizi1/[10,20]
)
print("-"*100)
print(
    dizi1+dizi2
)
print("-"*100)
print(
    dizi1*dizi2
)
print("-"*100)
matriks1=np.array([1,2,3])
matriks2=np.array([4,5,6])
matriks3=np.array([
    [4,5,6],
    [5,2,88],
    [22,5,33]
])
print(matriks1)
print(matriks2)
print(matriks3)
print("-"*100)
print(
    matriks1+matriks2
)
print("-"*100)
print(
    matriks1/matriks2
)
print("-"*100)
print(
    matriks1+matriks3

)
print("-"*100)
print(
    matriks1*matriks3
)
print("-"*100)
print(
    matriks3*matriks1.reshape(3,1)
)
print("-"*100)
print(
    matriks3**(0.5)#karekökünü aldı
)
print("-"*100)
print(
    matriks3.T
)
print("-"*100)
print(
    matriks3.sum(axis=0)#topla alt satıra  yaz demek aslında bu
)
print("-"*100)
print(
    matriks3.sum(axis=1)#buda sutun seklında  yaz demek aslında
)
print("-"*100)
print(
    matriks3.max(axis=0)#sutunda buluyor en büyügü
)
print("-"*100)
print(
    matriks3.max(axis=1)#satır olarak bakıyor
)
print("-"*100)
print(
    matriks3 % [3,5,7]# 3 5 7 e  bölümünden kaalnı verir
)
print("-"*100)
print(
    matriks3 // [3,5,7]

)
print("-"*100)
