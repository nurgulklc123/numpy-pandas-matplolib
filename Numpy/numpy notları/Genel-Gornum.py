from os.path import split
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
#numpy kütüphanesinde 2 boyuttan fazla veride üretebiliriz pandasta dataframe var o sadece 2 boyutlu
import random
"""
matrix=[[1,2,3,],
        [4,5,6,],
        [7,8,9,]]
dizi=np.array(matrix)
print(dizi)
print(
        [list(eleman) for eleman in dizi]
)

matrix3=[ #bu 3 boyutlu bir matrix oldu
        [[1,5],[5,4]],
        [[6,8],[8,7]]
]
print(matrix3)
"""


"""
#DİZİLERİN YAPIAI =DİZİLERNASIL ÜRETİLİR?
liste=[random.randint(1,10000) for eleman in range(9)]#bir boyutlu birde iki boyutluyu deneyelim
print(liste)
dizi=np.array(liste)
print(dizi)#elemanları dizi olarak yaptı
liste1=[[random.randint(1,10000) for eleman in range(9)] for sayi in range(100)]#iki boyutlu
print(liste1)
dizi1=np.array(liste1)
print(dizi1)
print(
        len(liste1)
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

"""




#DİZİLERİ TANIMLAMA İŞLEMLERİ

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
"""
dizi=np.array([1,2,3])
dizi=np.array(list(range(100)))#o dan 100 e kadar bir dizi üret dedik aslında burda
print(dizi)
#liste üreteciylede yapılır numpy sart degil
dizi1=np.array([eleman for eleman in range(100) if eleman % 2 ==0])#tek boyutlu tabiki
print(dizi1)
dizi2=np.zeros(10)
print(dizi2)
dizi3=np.zeros((5,3))#5 satır 3 sutundan sıfırlardan oluşan matrix üretti
print(dizi3)
dizi4=np.zeros((5,3,7))# 5 tane 3 sutun 7 elemanlı bir yapı oluşturdu 3 boyutlu bu
print(dizi4)
dizi5=np.ones((5,3))
print(dizi5)
print(
    dizi5.size
)#kaç eleman olduğunu gösterir
dizi6=np.empty(10) #sıfıra yakın rakamlar üretiyor
print(dizi6)
dizi7=np.empty(10, dtype="U5")#5 elemanlı strıng tanımladı u string için kullanılıyor ici boş
print(dizi7)
dizi8=np.arange(1,10,2)# 1 ile 9 arası dizi yapıyor 2 atlayarak yapıyor
print(dizi8)
dizi9=np.linspace(1,10,3)# 1 ile 10 arası 3 sayı getir diyoruz ama 3 eşit parcaya bölüyor gibi düşün
print(dizi9)
dizi10=np.random.random((10,5))#rasgele sayı üretir
print(dizi10)
dizi11=np.random.randint(1,10,(10,5))
print(dizi11)
dizi12=np.eye(5)#bu komut sıfırla birlerden oluşan 5 boyutlu bir matrix üret demek
print(dizi12)
dizi13=np.full((3,5),14)#3 satır 5 sutundan oluşan elemanları 14 olan bir matrix oluşturur
print(dizi13)
"""
"""
#DİZİ ÜRETEÇLERİ PARAMETRELERİ
dizi=np.random.normal(5,12,(5,17,3))#ortalaması 5 standart sapması 12 olan 5,17,3 hacimli bişe üretiriz
print(dizi)
np.random.seed(0)#normalde rasgele sayı üretir alttaki kod ama başına bu satırı yazarsan aynı sayıları üretir
dizi1=np.random.randint(1,10,15)
print(dizi1)
dizi2=np.arange(1,25).reshape(4,6)#digerleri gibi size ile boyutlandırılmıyor reshape kullanılmalı 25 sayı oldugu için 4,6 seçtim eleman acıkta kalmasın diyr

dizi3=np.arange(1,25).reshape(6,2,2)
print(dizi3)
print(
    dizi3.shape
 )
print(
   dizi3.tolist()#bütün elemaanları listeye cevirdi
)

"""
#Numpy Veri Türleri
# import numpy as np
"""Numpy kütüphanesinin Python veri türlerinden farklı olarak kendi veri türleri vardır. Veri türleri genelde kendisi atanır fakat bazı durumlarda müdahale etmeniz gerekebilir.
Veri Tipi         Tanımı
bool_      :      Boolean (True ve False)
int_       :      Tamsayı
int8       :      Byte (-128 ve 127 arası tamsayılardır)
int16      :      Integer (-32768 ve 32767 arası tamsayılardır)
int32      :      Integer (-2147483648 ve 2147483647 arası tamsayılar)
int64      :      Integer (-9223372036854775808 ve 9223372036854775807 arası tamsayılar)
uint8      :      Unsigned integer (0 ve 255 arası tamsayılar): Önünde u olması, unsigned anlamına gelir. Yani işaretsiz. Sonuç her zaman pozitif olup negatif sayıları içermez.
uint16     :      Unsigned integer (0 ve 65535 arası tamsayılar)
uint32     :      Unsigned integer (0 ve 4294967295 arası tamsayılar)
uint64     :      Unsigned integer (0 ve 18446744073709551615 arası tamsayılar)
float_     :      float64 ile aynıdır. Sadece kısa yazılmış şeklidir.
float16        :      Float: 5 basamağa kadar
float32        :      Float: 8 basamağa kadar
float64        :      Float: 11 basamağa kadar
complex_   :      Complex sayı
complex64  :      Complex sayı 32-bit floats
complex128 :      Complex sayı 64-bit floats
U16	:	String (Arkasındaki sayı eleman sayısını verir.
DİKKAT: Burada yer alan veri türlerini ezberlemenize gerek yoktur. Sadece bilgi olarak aklınızın bir yerinde bulunması yeterlidir.
Veri türü Numpy tarafından kendisi belirlenirken mümkün olan en düşük hafızayı kullanacak şekilde yol izler.
#Burada eğer ilgili veri türünün adını unutursanız bunu kolay yolu vardır. Bir tane basit dizi üretin ve kendi dizinizde yer alacak olan veri ile ilgili dizi.dtype komutu ile verinin türünü sordurun.


dizi=np.array([4])
print(
    type(dizi)  #pythonda böyle sorulur

)
print(
 dizi.dtype #numpyda böyle sorulur
)
dizi=np.array([4,5,3], dtype=np.int8) #böylede kendimiz verebiliriz türünü
print(
    dizi.dtype
)
"""


"""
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
    np.sort(dizi3,axis=0)#axix=0 sutuna göre siralama demek
)
print("-"*100)
print(
    np.sort(dizi3,axis=1)#axix=1 satırlara göre sırala demek
)

"""

"""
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
print(
    len(dizi)#bir der cünkü bu sadece büyük kutuya bakıyor altındakini nesne olarak görüyor
)
print(
    dizi.ndim
)#dizinin boyut sayısını verir
print(
    dizi.shape
)#dizinin seklini verir
liste=dizi.tolist()
print(liste)
print("-"*100)
dizi2=np.arange(10)
print(dizi2)
yeni_dizi=dizi2.reshape(5,2)#diziyi yeniden boyutlarıyoruz
print(yeni_dizi)

"""
"""
#DİZİLERDE ADRESLEME İŞLEMLERİ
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
print(dizi3[0,0,:3])
print(dizi3[0,:2,:2])
"""
"""
#FİLTRELEME İŞLEMLERİ
dizi=np.array(
    [[1,2,3,4,5,6],
     [7,8,9,10,11,12],
     [13,14,15,16,17,18],
     [19,20,21,22,23,24],
     [25,26,27,28,29,30],
     [31,32,33,34,35,36],
     [37,38,39,40,41,42]])
print(dizi)
print("-"*100)
print(
    dizi[dizi<7]
)
filtre=(dizi>15)
print(filtre)
print(dizi[filtre])
print("-"*100)
filtre1=(dizi>12) & (dizi<23)
print(filtre1)
print(dizi[filtre1])
print("-"*100)
filtre2=(dizi % 4 ==0)
print(filtre2)
print(dizi[filtre2])
print("-"*100)
filtre3=(dizi>=15) & (dizi<=30) & (dizi %3 == 0)
print(filtre3)
print(dizi[filtre3])
print("-"*100)
filtre4=(dizi>30) | (dizi<5)#5 ten küçük yada 30 dan büyük olanları getir
print(filtre4)
print(dizi[filtre4])
"""
"""
#DİZİ VERİLERİNİ DEĞİŞTİRMEK
dizi=np.array(
    [[1,2,3,4,5,6],
     [7,8,9,10,11,12],
     [13,14,15,16,17,18],
     [19,20,21,22,23,24],
     [25,26,27,28,29,30],
     [31,32,33,34,35,36],
     [37,38,39,40,41,42]]
)
print(dizi)
print("-"*100)
dizi1=np.zeros((5,4))
print(dizi1)
print(
    dizi[0,0]
)
dizi[0,0]=35432
print(dizi)
print("-"*100)
dizi[0]=4444
print(dizi)
print("-"*100)
dizi[:4,:]=4444
print(dizi)
print("-"*100)
dizi[:4,3:]=4444
print(dizi)
print("-"*100)
dizi[0]=[5,4,9,1214,5,111111]
print(dizi)
print("-"*100)
"""

"""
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
"""
#DİZİLERİ ALT DİZİLERE BÖLMEK
dizi=np.arange(1,101).reshape(10,10)
print(dizi)
#np.vsplit()vsplit ->düşey olarak böler
#np.hsplit()hsplit->yatayda bölüyoor
yeni_dizi=np.hsplit(dizi,2)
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
dizi1,dizi2=np.vsplit(dizi,2)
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
"""
"""
#TEMEL MATEMATİKSEL İŞLEMLER
#matematiksel işlemlerde eleman sayıları olmalı
dizi1=np.array([1,2])
dizi2=np.array([4,5])
print(dizi1)
print(dizi2)
print("-"*100)
print(
    dizi1+1#dizi birin bütün elemanına bir ekledi
)
print("-"*100)
print(
    dizi2*5
)
print("-"*100)
print(
    dizi1+[10,20]
)
print("-"*100)
print(
    dizi2-[10,20]
)
print("-"*100)
print(
    dizi1/[10,20]
)
print("-"*100)
print(
    dizi1+dizi2
)
print("-"*100)
print(
    dizi1*dizi2
)
print("-"*100)
matriks1=np.array([1,2,3])
matriks2=np.array([4,5,6])
matriks3=np.array([
    [4,5,6],
    [5,2,88],
    [22,5,33]
])
print(matriks1)
print(matriks2)
print(matriks3)
print("-"*100)
print(
    matriks1+matriks2
)
print("-"*100)
print(
    matriks1/matriks2
)
print("-"*100)
print(
    matriks1+matriks3

)
print("-"*100)
print(
    matriks1*matriks3
)
print("-"*100)
print(
    matriks3*matriks1.reshape(3,1)
)
print("-"*100)
print(
    matriks3**(0.5)#karekökünü aldı
)
print("-"*100)
print(
    matriks3.T
)
print("-"*100)
print(
    matriks3.sum(axis=0)#topla alt satıra  yaz demek aslında bu
)
print("-"*100)
print(
    matriks3.sum(axis=1)#buda sutun seklında  yaz demek aslında
)
print("-"*100)
print(
    matriks3.max(axis=0)#sutunda buluyor en büyügü
)
print("-"*100)
print(
    matriks3.max(axis=1)#satır olarak bakıyor
)
print("-"*100)
print(
    matriks3 % [3,5,7]# 3 5 7 e  bölümünden kaalnı verir
)
print("-"*100)
print(
    matriks3 // [3,5,7]

)
print("-"*100)
"""
"""
#TRİGONOMETRİK VE LOGARİTMİK İŞLEMLER

np.pi
np.sin
np.cos
np.tan
np.arcsin
np.arctan
np.arctan2
np.arctan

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

np.any():eger bir tanesi bile true ise cevap true oluyor
np.all():#tamamı true ise cevap true oluyor bir tanesi bile false cevap false oluyor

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
"""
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





























































































































































































































































































































































