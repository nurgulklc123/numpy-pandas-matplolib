import numpy as np
import random
#DİZİLERDE BİRLEŞTİRME İŞLEMLERİ
dizi1=np.array([[1,2],[3,4]])
dizi2=np.array([[5,6]])
print(dizi1)
print(dizi2)
print("-"*100)
dizi3=np.concatenate((dizi1,dizi2))#numpyda birleştirme işlemi böyle yapılıyor
print(dizi3)
print("-"*100)
dizi3=dizi1 + dizi2#böyle yaparsan sadece elemanları toplar
print(dizi3)
print("-"*100)
dizi4=np.concatenate((dizi1,dizi1),axis=1)#dizi1 ve dizi1 dedim boyutları aynı oldgunu için dizi2 nin boyutları dizi1 le aynı degil axix=1 sutun
print(dizi4)
print("-"*100)
dizi5=np.vstack((dizi1,dizi2))
print(dizi5)
print("-"*100)
#vstack=concatenate(axis=0)
"""
1️⃣ np.concatenate

Genel bir birleştirme fonksiyonu

İstediğin eksende (axis) birleştirme yapabilirsin

Kullanımı:

np.concatenate((A, B), axis=0)  # satır ekleme
np.concatenate((A, B), axis=1)  # sütun ekleme


Esnek, hem satır hem sütun ekleme yapabilirsin

2️⃣ np.vstack

Dikey birleştirme (vertical stack) için özel bir kısayol

vstack her zaman axis=0 gibi çalışır → yani satır ekler

Kullanımı:

np.vstack((A, B))


vstack aslında concatenate(axis=0) ile aynı

Ama yazımı daha kolay ve okunaklı

3️⃣ Örnek
A = np.array([[1,2],
              [3,4]])
B = np.array([[5,6]])

np.concatenate((A, B), axis=0)
# [[1 2]
#  [3 4]
#  [5 6]]

np.vstack((A, B))
# [[1 2]
#  [3 4]
#  [5 6]]


Sonuç tamamen aynı
"""


