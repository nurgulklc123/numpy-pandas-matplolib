import numpy as np
import random
#NUMPY UYGULAMALARI
liste=[
    139,138,131,119,129,130,124,126,163,141,
    145,113,148,155,121,142,136,153,132,147,
    126,143,130,122,135,155,143,122,138,149,
    137,123,114,125,150,129,128,138,123,150,
    120,129,128,149,134]
dizi=np.array(liste).reshape(9,5)
print(
    dizi.size)
print(
    dizi
)
print("-"*100)
print(
    dizi.sum(axis=0)#toplama işlemini sutunlara göre yaptı ve alt satıra yazdı
)
print("-"*100)
print(
    dizi.sum(axis=1)#toplama işlemini satırlara göre yaptı  ve yazdi
)
print("-"*100)
print(
    np.round(dizi.mean(axis=0),2)
)
print("-"*100)
print(
     np.median(dizi,axis=0)
)
print("-"*100)
print(
    np.sum(dizi,axis=1)
)
print("-"*100)
print(
    np.sum(dizi,axis=1).reshape(9,1)
)
print("-"*100)
#ortalamanın altındaki yada üzerindekini listele
print(
    dizi[dizi>np.mean(dizi)]#ortalanın üzerindekiler
)
print("-"*100)
print(
    np.sum(dizi[dizi<np.mean(dizi)])#ortalamanın altındakilerinin toplamını veriyor
)
print("-"*100)
print(
    np.any(dizi>130)#en az birtanesi true ise degerim true olur
)
print("-"*100)
print(
    np.all(dizi>130)#birtanesi bile false cevap false 130 dan küçük degerler varmış demekki

)
print("-"*100)
