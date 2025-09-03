import numpy as np
import random
#DİZİLERİ ALT DİZİLERE BÖLMEK
dizi=np.arange(1,101).reshape(10,10)# 1 den 100 e kadar sayılaarla 10,10 boyutlu dizi
print(dizi)
#np.vsplit()vsplit ->düşey olarak böler
#np.hsplit()hsplit->yatayda bölüyoor
yeni_dizi=np.hsplit(dizi,2)# yatakyda bölüyor 10 satır 5 sutun oluyor 10x5

print(yeni_dizi)
print("-"*100)
print(
    yeni_dizi[0]#ikiye böldü birincisini yazdır
)
print("-"*100)
print(
    yeni_dizi[1]
)
print("-"*100)
#yada aşagıdaki python yöntemiyle yapabilirsin
dizi1,dizi2=np.hsplit(dizi,2)
print(dizi1)
print(dizi2)
print("-"*100)
dizi1,dizi2=np.vsplit(dizi,2)#5x10
print(dizi1)
print(dizi2)
print("-"*100)
#belli sutun ve satırlara göre bölmek
yeni_dizi=np.hsplit(dizi,(3,5,7))# 3 sutuna kadar böldü 5 sutuna kadar 4 ile 5 i ayrı böldü 7 diyince 6 10 a kadar ayrı böldü
print(yeni_dizi)
print("-"*100)
print(yeni_dizi[0])
print("-"*100)
yeni_dizi=np.vsplit(dizi,(3,5,7))
print(yeni_dizi)
print("-"*100)
print(yeni_dizi[1])
print("-"*100)
#spliti unuttugnu düşünelim adresleme sistemiylede yapabiliriz
yeni_dizi1=dizi[:3]#3 üncü sutundan böl
print(yeni_dizi1)
print("-"*100)