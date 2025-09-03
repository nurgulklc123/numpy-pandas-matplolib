import numpy as np
#DİZİLERDE ADRESLEME İŞLEMLERİ
"""
dizi[start:stop:step]
start → hangi indeksten başlasın (boşsa baştan)

stop → hangi indekste bitsin (boşsa sonuna kadar)

step → kaçar adım atarak ilerlesin
"""
dizi=np.array([99,30,95,37,82,25,68,93,10,93])
print(dizi)
print(dizi[0])# dizinin sıfırncı elemanı
print(dizi[0:4])#sıfırla 4 arasını ver
print(dizi[:5])#başlangınctan 5 e kadar ver
print(dizi[4:])#4 ve sonrası için bu kullanılıyor
print(dizi[::2])
print("-"*100)
dizi2=np.array([[35, 78, 170, 89, 191, 92, 189, 197, 102, 20],
              [4, 184, 58, 22, 128, 200, 160, 19, 52, 59],
              [3, 85, 59, 115, 2, 135, 77, 194, 101, 178],
              [38, 36, 84, 49, 119, 94, 4, 170, 74, 108],
              [21, 76, 177, 127, 70, 120, 90, 28, 49, 134]])
#iki boyutlu olursa ne olur ona bakalım
print(dizi2)
print("-"*100)
print(dizi2[0][0])#sıfırıncı satır sıfırıncı sutun olarak algıladı
print(dizi2[3][3:])
print(dizi2[1:4,:2]) # 1 ile 4 arasının ilk iki elemanını getir
print(dizi2[0,0])
print(dizi2[3,4])
print(dizi2[:,0])#tüm satırlardan birinci sutunu getir
print(dizi2[1,2:])#birinci satır 2 sutundan sonrası
print(dizi2[:,[0,5]])#bütün satırlar ve sıfırjncı beşinci sutun arası
print(dizi2[0,3],[0,5])#kesişimini verdi
print("-"*100)
dizi3=np.array(
[
    [
        [1,2,3,4,5,6,7],
        [8,9,10,11,12,13,14]
    ],
    [
        [15,16,17,18,19,20,21],
        [22,23,24,25,26,27,28]
    ],
    [
        [20,30,31,32,33,34,35],
        [36,37,38,39,40,41,42]
    ]
])
print(
    dizi3.ndim#dizinin boyutunu veriyor
)
print(dizi3.shape)#ana dizinin 3 elemanı var
print("-"*100)
print(dizi3[0])
print(dizi3[0,0,:3])# sıfırıncı blok sıfırıncı satır o dan 2. indexe kadar  olan sutnları al
print(dizi3[0,:2,:2])
