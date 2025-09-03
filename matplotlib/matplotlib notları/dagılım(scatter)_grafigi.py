import matplotlib.pyplot as plt
import random
import numpy as np
a=[round(random.normalvariate(25,5),2) for sayi in range(200)]# ortalasmı 25 standart sapması 5 olan sayılar  2 basamaga kadar round(yuvarla) yap
b=[random.randint(1,50) for sayi in range(200)] # 1 ile 50 arası sayılar
plt.scatter(x=a,y=b,color="red",label="veriler")
plt.scatter(x=[10,20,30,40,50],y=[12,15,22,61,5],color="blue",label="satışlar")
plt.legend()
#havalımanındaki yolcu dagilimini gösteren grafik cizicez
donemler= ["2008 Ocak", "2008 Şubat", "2008 Mart", "2008 Nisan", "2008 Mayıs", "2008 Haziran", "2008 Temmuz", "2008 Ağustos", "2008 Eylül", "2008 Ekim", "2008 Kasım", "2008 Aralık", "2009 Ocak",
           "2009 Şubat", "2009 Mart", "2009 Nisan", "2009 Mayıs", "2009 Haziran", "2009 Temmuz", "2009 Ağustos", "2009 Eylül", "2009 Ekim", "2009 Kasım", "2009 Aralık", "2010 Ocak", "2010 Şubat",
           "2010 Mart", "2010 Nisan", "2010 Mayıs", "2010 Haziran", "2010 Temmuz", "2010 Ağustos", "2010 Eylül", "2010 Ekim", "2010 Kasım", "2010 Aralık", "2011 Ocak", "2011 Şubat", "2011 Mart",
           "2011 Nisan", "2011 Mayıs", "2011 Haziran", "2011 Temmuz", "2011 Ağustos", "2011 Eylül", "2011 Ekim", "2011 Kasım", "2011 Aralık", "2012 Ocak", "2012 Şubat", "2012 Mart", "2012 Nisan",
           "2012 Mayıs", "2012 Haziran", "2012 Temmuz", "2012 Ağustos"]
yolcu_sayisi=[2644539, 2359800, 2925918, 3024973, 3177100, 3419595, 3649702, 3650668, 3191526, 3249428, 2971484, 3074209, 2785466, 2515361, 3105958, 3139059, 3380355, 3612886, 3765824, 3771842,
              3356365, 3490100, 3163659, 3167124, 2883810, 2610667, 3129205, 3200527, 3547804, 3766323, 3935589, 3917884, 3564970, 3602455, 3326859, 3441693, 3211600, 2998119, 3472440, 3563007,
              3820570, 4107195, 4284443, 4356216, 3819379, 3844987, 3478890, 3443039, 3204637, 2966477, 3593364, 3604104, 3933016, 4146797, 4176486, 4347059]
grafik=plt.scatter(x=donemler,y=yolcu_sayisi)
plt.plot(donemler,yolcu_sayisi)
plt.xticks(rotation=90)#etiketleri 90 derece dönder
plt.show()



























































































