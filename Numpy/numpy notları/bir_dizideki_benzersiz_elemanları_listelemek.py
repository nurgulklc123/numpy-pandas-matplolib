#tekrar eden elemanları sildricez
import numpy as np
liste=[12,15,8,15,15,11,2,5,17,2,24,16]
dizi=np.array(liste)
print(dizi)
print("-"*100)
print(
    np.unique(dizi)
)
print("-"*100)
#benzersiz olanların index numaralarını nasıl tespit edilir
benzersiz_degerler_dizi,index_numaraları,tekrar_sayısı=np.unique(dizi,return_index=True,return_counts=True)
print(benzersiz_degerler_dizi)#benzersiz olan elemanları ve index numaralarını verdi tekrar sayısınıda verdi
print(index_numaraları)
print(tekrar_sayısı)
print("-"*100)
dizi=np.array([[1,2,3,4],[5,6,7,8],[9,10,11,12],[1,2,3,4]])
print(dizi)
print("-"*100)
print(
    np.unique(dizi,axis=0)
)
print("-"*100)
print(
    np.unique(dizi,axis=1)
)

















"""
1️⃣ Liste (list)

Python’un temel veri yapısı

Elemanları farklı türde olabilir: int, float, str vs.

Boyutu sabit değil → istediğin zaman ekleme, çıkarma yapabilirsin

İşlem hızı NumPy dizilerine göre yavaş

liste = [1, 2, 3, "Ali", 5.6]
print(type(liste))  # <class 'list'>


Avantaj: esnek, farklı veri tiplerini bir arada tutabilir

Dezavantaj: büyük veri ve matematiksel işlemler için yavaş

2️⃣ NumPy Dizi (numpy.array)

numpy kütüphanesinin çok boyutlu dizi yapısı

Elemanlar aynı veri tipinde olmalı (dtype)

Boyutu sabit, işlemler çok hızlı ve optimize

Matematiksel işlemler kolay: toplama, çarpma, matris işlemleri
"""