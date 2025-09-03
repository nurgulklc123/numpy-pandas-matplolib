import numpy as np
import random
import matplotlib.pyplot as plt

#TRİGONOMETRİK VE LOGARİTMİK İŞLEMLER
"""
np.pi
np.sin
np.cos
np.tan
np.arcsin
np.arctan
np.arctan2
np.arctan
"""
print(
    np.pi
)
print("-"*100)
print(
    np.sin(np.pi)
)
print("-"*100)
print(
    np.cos(np.pi)
)
print("-"*100)
print(
    np.tan(np.pi)
)
print("-"*100)
dizi=np.linspace(0,np.pi,100)
print(dizi)
print("-"*100)
sinus_dizisi=np.round(np.sin(dizi))#round yuvarlama yapıyor
print(sinus_dizisi)
print("-"*100)
#logaritmik işlemler
dizi=np.arange(1,11)
print(dizi)
print("-"*100)
print(
    dizi**2
)
print("-"*100)
print(
    np.exp(dizi)# e üzeri 1 den 11 e kadar olan tüm sayılar
)
print("-"*100)
print(
    np.log(dizi)# ln fonksiyonu bu aslında
)
print("-"*100)
#istatik foknsiyonları
np.random.seed(0)
dizi1=np.random.random(10)
print(dizi1)
print("-"*100)
"""
np.sum():toplam
np.product(): veya np.prod():carpma işlemi
np.mean():ortalama
np.std():standart sapma
np.var():varyans-> standart sapmanın karesi
np.min():minimum
np.max():maxımum
np.argmin():degerin minimum olan elemanın indeks numarası
np.argmax():degerin maxımum olan indeks numarası
np.median():ortalama
"""
print("-"*100)
print(
    np.sum(dizi)
)
print("-"*100)
print(
    np.mean(dizi)
)
print("-"*100)
print(
    np.std(dizi)
)
print("-"*100)
print(
    np.var(dizi)
)
print("-"*100)

#np.any()  eger bir tanesi bile true ise cevap true oluyor
#np.all() tamamı true ise cevap true oluyor bir tanesi bile false cevap false oluyor

liste=[
    139,138,131,119,129,130,124,126,163,141,
    145,113,148,155,121,142,136,153,132,147,
    126,143,130,122,135,155,143,122,138,149,
    137,123,114,125,150,129,128,138,123,150,
    120,129,128,149,134]
print(liste)
print("-"*100)
print(
   "boy toplamı:",np.sum(liste)
)
print("-"*100)
print(
    "boy ortalaması:",round(np.mean(liste),2)#diziye cevirmemize gerek yok liste şeklindede calışır
)
print("-"*100)
print(
    "boy standart sapma:",np.std(liste),"cm"
)
print("-"*100)
print(
    "boy en yüksek:",np.max(liste)
)
print("-"*100)
print(
    "boy en düşük:",np.min(liste)
)
print("-"*100)
plt.hist(liste)
plt.title("sınıf boy uzunluğu")
plt.xlabel("boy(cm)")
plt.ylabel("ögrençi adeti")
plt.show()