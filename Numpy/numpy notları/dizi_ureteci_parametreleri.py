import numpy as np
import random
#DİZİ ÜRETEÇLERİ PARAMETRELERİ
dizi=np.random.normal(5,12,(5,17,3))#ortalaması 5 standart sapması 12 olan 5,17,3 hacimli bişe üretiriz
print(dizi)
print("-"*100)
np.random.seed(0)#normalde rasgele sayı üretir alttaki kod ama başına bu satırı yazarsan aynı sayıları üretir
dizi1=np.random.randint(1,10,15)
print(dizi1)
print("-"*100)
dizi2=np.arange(1,25).reshape(4,6)#digerleri gibi size ile boyutlandırılmıyor reshape kullanılmalı 25 sayı oldugu için 4,6 seçtim eleman acıkta kalmasın diyr
print(dizi2)
print("-"*100)
dizi3=np.arange(1,25).reshape(6,2,2)
print(dizi3)
print("-"*100)
print(
    dizi3.shape #boyutları verir
 )
print(
   dizi3.tolist()#bütün elemaanları listeye cevirdi
)
print("-"*100)
