#İki Boyutlu Verilerde Tablo Ekleme
"""
Bu örnekte bir DataFrame vardır. Burada yer alan DataFrame ile grafik çizilecektir.
. Aylar x ekseninde olacak şekilde her bir hesap için çubuk grafik çiziniz.
. Grafiğe tablo ekleyiniz.
. Çubukların üzerine değerleri gösteren etiketler koyun."""
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
from pandas import DataFrame

aylar=["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"]
hesaplar=["BEH", "Çek", "Hisse Senedi", "Mevduat"]
veriler=[[2527, 122372, 320792, 192729],
         [2100, 144020, 370931, 198979],
         [1700, 137397, 394881, 134989],
         [1809, 115905, 232656, 148298],
         [200, 152402, 193305, 118017],
         [3145, 133710, 183970, 124042],
         [200, 98343, 284197, 97178],
         [4682, 112496, 237233, 115764],
         [4745, 95709, 109520, 110685],
         [750, 110053, 244825, 199459],
         [700, 134627, 258673, 104164],
         [3264, 130880, 314862, 144955]]
df=DataFrame(data=veriler,index=aylar,columns=hesaplar)
print(df)
g1=plt.bar(x=np.array(range(1,13)), height=df["BEH"],width=0.24)#0.24 yapmaızın nedeni hesap 4 adet var 4 tanesi 0.96 yapiyor biri gecmemezi gerekiyor
g2=plt.bar(x=np.array(range(1,13))+0.25, height=df["Çek"],width=0.24)
g3=plt.bar(x=np.array(range(1,13))+0.50, height=df["Hisse Senedi"],width=0.24)
g4=plt.bar(x=np.array(range(1,13))+0.75, height=df["Mevduat"],width=0.24)
plt.table(cellText=np.array(veriler).T,rowLabels=hesaplar,colLabels=aylar)
plt.bar_label(container=g1,labels=df["BEH"],label_type="edge")
plt.bar_label(container=g2,labels=df["Çek"],label_type="edge")
plt.bar_label(container=g3,labels=df["Hisse Senedi"],label_type="edge")
plt.bar_label(container=g4,labels=df["Mevduat"],label_type="edge")
plt.xticks([])




#üst üste grafikler olmasını istersek
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
from pandas import DataFrame

aylar=["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"]
hesaplar=["BEH", "Çek", "Hisse Senedi", "Mevduat"]
veriler=[[2527, 122372, 320792, 192729],
         [2100, 144020, 370931, 198979],
         [1700, 137397, 394881, 134989],
         [1809, 115905, 232656, 148298],
         [200, 152402, 193305, 118017],
         [3145, 133710, 183970, 124042],
         [200, 98343, 284197, 97178],
         [4682, 112496, 237233, 115764],
         [4745, 95709, 109520, 110685],
         [750, 110053, 244825, 199459],
         [700, 134627, 258673, 104164],
         [3264, 130880, 314862, 144955]]
df=DataFrame(data=veriler,index=aylar,columns=hesaplar)
print(df)
g1=plt.bar(x=np.array(range(1,13)), height=df["BEH"],width=0.9,bottom=0)
g2=plt.bar(x=np.array(range(1,13)), height=df["Çek"],width=0.9,bottom=df["BEH"])
g3=plt.bar(x=np.array(range(1,13)), height=df["Hisse Senedi"],width=0.9,bottom=df["BEH"]+df["Çek"])
g4=plt.bar(x=np.array(range(1,13)), height=df["Mevduat"],width=0.9,bottom=df["BEH"]+df["Çek"]+df["Hisse Senedi"])
plt.table(cellText=np.array(veriler).T,rowLabels=hesaplar,colLabels=aylar)
plt.bar_label(container=g1,labels=df["BEH"],label_type="center")
plt.bar_label(container=g2,labels=df["Çek"],label_type="center")
plt.bar_label(container=g3,labels=df["Hisse Senedi"],label_type="center")
plt.bar_label(container=g4,labels=df["Mevduat"],label_type="center")
plt.xticks([])
plt.show()















"""
📌 plt.table(...) fonksiyonu

Matplotlib’de grafiğin içine küçük bir tablo eklemeye yarıyor. Parametreleri:

cellText → tablonun içindeki veriler (hücrelerde yazacak sayılar).

rowLabels → satır başlıkları.

colLabels → sütun başlıkları.

loc → tablonun nereye yerleşeceği.
"""



"""
Normalde plt.bar ne ister?

plt.bar(x, height) fonksiyonu her bar için bir x konumu ve bar yüksekliği ister.

x → çubuğun yataydaki yeri.

height → çubuğun boyu.

Senin veriler nasıl?

df["BEH"] → 12 tane sayı (Ocak–Aralık için değerler).

Ama Matplotlib bar çizerken sayısal bir x konumu istiyor.

Yani Ocak, Şubat, Mart gibi string veriler doğrudan bar konumu olamıyor.
Bunları temsil edecek sayısal x değerleri lazım. İşte burada:
"""