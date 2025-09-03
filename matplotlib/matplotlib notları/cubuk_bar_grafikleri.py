import matplotlib.pyplot as plt
import random
"""
plt.close("all")
aylar=["ocak","subat","mart","nisan","mayıs","haziran","temmuz","ağustos","eylül","ekim","kasım","aralık"]
satislar=[random.randint(100,150) +sayi*15 for sayi in range(12)]#dümdüz 1 den 12 e  giden bir grafik olmasın diyerandom randint uyguladım
print(satislar)
plt.subplot(2,1,1)
plt.plot(aylar,satislar,"b-.",label="satis miktarlari")
plt.legend(loc="best")
plt.title("satis miktarlari")
plt.subplot(2,1,2)
plt.bar(aylar,satislar,
        color="green",
        label="tutarlar",)
plt.title("aylık satış verileri",pad=1)
plt.xlabel("aylar")
plt.ylabel("satis tutarları")
plt.legend(loc="best")
"""
#eger birden fazla grafik aynı zemine cizilecekse
urun1_x=[0.25,2.25,3.25,5.25,7.25]
urun1_y=[300,400,200,600,700]
plt.bar(urun1_x,urun1_y,
        label="Ürün 1",
        color='b',
        width=0.5) #Buradaki çubuk genişliğine dikkat edin. urun1_x parametresi ile birlikte düşünün.0.5 tam yarısnı kapmadı öyle düşün mesele 2 ile 2.5 arası oldu


urun2_x=[0.75,1.75,2.75,3.75,4.75]
urun2_y=[50,30,20,50,60]
plt.bar(urun2_x,urun2_y,
        label="ürün 2",
        color='g',
        width=0.75)# mesela 2.75 için düşün  2 ye böl 0.375 oluyor 2.75-0.375=2.375 ile 2.75+0.375=3.125 2.375 ile 3.125 arası 2.75 oluyor
plt.legend(loc="best")
plt.xlabel("urun1")
plt.ylabel("urun2")
plt.title("gelirler")
plt.show()










plt.show()