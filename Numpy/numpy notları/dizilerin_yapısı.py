import numpy as np
import random
#DİZİLERİN YAPIAI =DİZİLERNASIL ÜRETİLİR?
liste=[random.randint(1,10000) for eleman in range(9)]#1 den 10000 e kadar tam sayılar üret ve 9 defa döndür bunu
print(liste)
dizi=np.array(liste)
print(dizi)#elemanları dizi olarak yaptı
print("-"*100)
liste1=[[random.randint(1,10000) for eleman in range(9)] for sayi in range(100)]#iki boyutlu 1 den 10000 ee kadar 9 defadöndür ve 100 liste oluştur
print(liste1)
dizi1=np.array(liste1)
print(dizi1)
print(
        len(liste1)#listenin uzunlugunu verir
)
print(
        dizi.dtype#numpyda böyle sorulur
)
print(
        type(dizi)#paythonda tipi böyle sorulur
)
dizi2=np.array([1,2,3])
dizi3=np.array([1.2,4.5])
dizi4=np.array(["Ali","Veli"])
dizi5=np.array(["Salih",1.1,3])#hepsini streing olarak algıladı
print(dizi5)
print(
        dizi2.dtype
)
print(
        dizi3.dtype
)
print(
        dizi4.dtype
)
print(
        dizi5.dtype
)
