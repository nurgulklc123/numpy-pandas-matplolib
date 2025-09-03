import numpy as np
import matplotlib.pyplot as plt
donemler=["ocak","şubat","mart","nisan","mayıs","haziran","temmuz","ağustos","eylül","ekim","kasım","aralık"]
satislar=[19,15,19,16,22,24,24,19,17,15,21,23]
kumalatif_satislar=list()#kendinden önceki satışları topluyor
for sayi in range(len(donemler)):
    kumalatif_satislar.append(sum( satislar[:(sayi+1)]) )
print(kumalatif_satislar)


grafik=plt.bar(donemler,satislar)
for sayi in range(0,12):
    plt.text(x=donemler[sayi],
             y=satislar[sayi]+1, #satışlardan 1 birim üste yazmasını istiyoruz
             s=satislar[sayi],
             fontsize=12,)
"""
plt.text(x="ocak",y=20,s="Merhaba",fontsize=11)
plot grafiginde bar_label olmadıgı için eger grafigin üzerine bişe yazka istersek text yöntemini kullanmalıyız bar da da plottada bu yöntem geçerli olur
ben bunu 12 tane ay oldugu için 12 defa yazmka zor olacaği için for döngüsüün kullanmalıyız

"""


plt.show()
donemler=["ocak","şubat","mart","nisan","mayıs","haziran","temmuz","ağustos","eylül","ekim","kasım","aralık"]
satislar=[19,15,19,16,22,24,24,19,17,15,21,23]
kumalatif_satislar=list()#kendinden önceki satışları topluyor
for sayi in range(len(donemler)):
    kumalatif_satislar.append(sum( satislar[:(sayi+1)]) )
print(kumalatif_satislar)


grafik=plt.bar(donemler,satislar)
plt.plot(donemler,kumalatif_satislar)
plt.show()






























"""

🔎 Mantığı şöyle çalışıyor:

satislar mesela [10, 20, 30, 40] olsun.

sayi döngüyle 0 → 1 → 2 → 3 değerlerini alıyor.

Her adımda:

sayi=0 → satislar[:1] → [10] → toplamı 10 → listeye eklenir

sayi=1 → satislar[:2] → [10, 20] → toplamı 30 → eklenir

sayi=2 → satislar[:3] → [10, 20, 30] → toplamı 60 → eklenir

sayi=3 → satislar[:4] → [10, 20, 30, 40] → toplamı 100 → eklenir

"""