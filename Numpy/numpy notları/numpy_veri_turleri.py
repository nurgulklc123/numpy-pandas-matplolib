import numpy as np
import random

#Numpy Veri Türleri
"""
Numpy kütüphanesinin Python veri türlerinden farklı olarak kendi veri türleri vardır. Veri türleri genelde kendisi atanır fakat bazı durumlarda müdahale etmeniz gerekebilir.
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
"""

dizi=np.array([4])#bir elemanllı bir numpy dizisi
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



