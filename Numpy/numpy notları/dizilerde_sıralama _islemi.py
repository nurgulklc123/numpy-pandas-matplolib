import numpy as np
import random
#DİZİLERDE SIRALAMA İŞLEMLERİ
dizi=np.array(
    [random.randint(1,100) for eleman  in range(10)]#10 tane sayı üretti 1 ile 100 arasında

)
print(dizi)
dizi2=np.random.randint(1,100,10)#böylede yapılabilir yukarda liste üreteciyle yapıldı
print(dizi2)
sirali_dizi=np.sort(dizi2)#siralı sekilde yazdı küçükten büyüge
print(sirali_dizi)
sirali_dizi2=np.sort(dizi2)[::-1]#büyükten küçüğe
print(sirali_dizi2)
print(
    np.argsort(dizi2)#sadece index numaralarını göstermekiçin
)
print("-"*100)
dizi3=np.array([[56, 41, 58, 44, 60, 37, 99, 41, 40, 14],
               [43, 38, 24, 11, 65, 3, 66, 25, 46, 55],
               [63, 26, 85, 73, 38, 52, 70, 70, 20, 28],
               [78, 76, 87, 23, 39, 1, 84, 99, 3, 93],
               [74, 52, 16, 96, 68, 32, 95, 21, 87, 93],
               [78, 52, 85, 35, 77, 59, 65, 74, 22, 11],
               [15, 22, 10, 67, 31, 64, 59, 25, 49, 34],
               [99, 25, 78, 84, 43, 98, 5, 41, 30, 54],
               [56, 2, 81, 77, 66, 91, 96, 13, 49, 63],
               [86, 95, 75, 99, 20, 66, 43, 70, 67, 93]])
print(dizi3)
print("-"*100)
print(
    np.sort(dizi3)#satırlara göre küçükten büyüğe sıralıyor
)
print("-"*100)
print(
    np.sort(dizi3,axis=0)#axix=0 sutuna göre siralama demek küçükten büyüge siralar sutunları
)
print("-"*100)
print(
    np.sort(dizi3,axis=1)#axix=1 satırlara göre sırala demek küçükten büyüge satırları sıralar
)
