#DİZİLERİ TANIMLAMA İŞLEMLERİ
import numpy as np
import random
"""
np.array() dizi tanımlamak
np.zeros()dizilerin elemanı sıfırdan oluşr
np.ones()dizilerin elemanı birlerden oluşur
np.empty() dizlerin boş elemanlardan oluşmasınnı istiyorsak boyutladınrma yapmak için rasgele  sayılardan oluşuyor
np.arange()belli bir siraya göre düzenlemek
np.linspace()
np.random.random()
np.random.randint()
np.eye()
"""

dizi=np.array([1,2,3])
dizi=np.array(list(range(100)))#o dan 100 e kadar bir dizi üret dedik aslında burda
print(dizi)
print("-"*100)
#liste üreteciylede yapılır numpy sart degil
dizi1=np.array([eleman for eleman in range(100) if eleman % 2 ==0])#tek boyutlu tabiki
print(dizi1)
print("-"*100)
dizi2=np.zeros(10)
print(dizi2)
print("-"*100)
dizi3=np.zeros((5,3))#5 satır 3 sutundan sıfırlardan oluşan matrix üretti
print(dizi3)
print("-"*100)
dizi4=np.zeros((5,3,7))# 5 tane 3 sutun 7 elemanlı bir yapı oluşturdu 3 boyutlu bu
print(dizi4)
print("-"*100)

dizi5=np.ones((5,3))
print(dizi5)
print(
    dizi5.size
)#kaç eleman olduğunu gösterir
print("-"*100)
dizi6=np.empty(10) #sıfıra yakın rakamlar üretiyor
print(dizi6)
print("-"*100)
dizi7=np.empty(10, dtype="U5")#5 elemanlı strıng tanımladı u string için kullanılıyor ici boş
print(dizi7)
print("-"*100)
dizi8=np.arange(1,10,2)# 1 ile 9 arası dizi yapıyor 2 atlayarak yapıyor
print(dizi8)
print("-"*100)
dizi9=np.linspace(1,10,3)# 1 ile 10 arası 3 sayı getir diyoruz ama 3 eşit parcaya bölüyor gibi düşün
print(dizi9)
print("-"*100)
dizi10=np.random.random((10,5))#rasgele sayı üretir
print(dizi10)
print("-"*100)
dizi11=np.random.randint(1,10,(10,5))
print(dizi11)
print("-"*100)
dizi12=np.eye(5)#bu komut sıfırla birlerden oluşan 5 boyutlu bir matrix üret demek
print(dizi12)
print("-"*100)
dizi13=np.full((3,5),14)#3 satır 5 sutundan oluşan elemanları 14 olan bir matrix oluşturur
print(dizi13)
print("-"*100)
