import numpy as np
import random

#DİZİLERLE İLGİLİ BİLGİ ALMA

dizi = np.array([
    [
        [
            [0, 1, 2, 3],
            [4, 5, 6, 7]
        ],
        [
            [0, 1, 2, 3],
            [4, 5, 6, 7]
        ],
        [
            [0, 1, 2, 3],
            [4, 5, 6, 7]
        ]
    ]
])
print(
    dizi.size
)#dizinin eleman sayısını veriyor
print(dizi.shape)
print(
    len(dizi)#bir der cünkü bu sadece büyük kutuya bakıyor altındakini nesne olarak görüyor
)
print(
    dizi.ndim
)#dizinin boyut sayısını verir
print(
    dizi.shape
)#dizinin seklini verir
liste=dizi.tolist()#numpy dizisini python listesine cevirir
print(liste)
print("-"*100)
dizi2=np.arange(10)
print(dizi2)
yeni_dizi=dizi2.reshape(5,2)#diziyi yeniden boyutlarıyoruz
print(yeni_dizi)
