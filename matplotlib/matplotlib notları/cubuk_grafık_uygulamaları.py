import matplotlib.pyplot as plt
import numpy as np
satislar= np.array([[30,25,50,20],
                  [40,23,51,17],
                  [35,22,45,19]])
subeler=["Ankara","İstanbul","İzmir"]
yillar= np.array([2018,2019,2020,2021])
#üstte satişlarda 3 satır 4 sutun var şubeler 3 oldugu için satırları ifade ediyor yillarda sutunlari ifade ediyır
ankara_grafik=plt.bar(x=yillar,
        height=satislar[0],
        bottom=0,
        width=0.8,
        label="Ankara",)
istanbul_grafik=plt.bar(x=yillar,
        height=satislar[1],
        bottom=satislar[0],
        width=0.8,
        label="İstanbul",)
izmir_grafik=plt.bar(x=yillar,
        height=satislar[2],
        bottom=satislar[0]+satislar[1],
        width=0.8,
        label="İzmir",)

plt.bar_label(container=ankara_grafik,labels=satislar[0],label_type="center")
plt.bar_label(container=istanbul_grafik,labels=satislar[1],label_type="center")
plt.bar_label(container=izmir_grafik,labels=satislar[2],label_type="center")
plt.xticks(yillar,yillar)#araya küsüratlı sayıları koymasın diye
plt.title("şehir satış verileri")
plt.legend()
plt.show()


#grafikleri alt grafik olarak yapmak istersek
satislar= np.array([[30,25,50,20],
                  [40,23,51,17],
                  [35,22,45,19]])
subeler=["Ankara","İstanbul","İzmir"]
yillar= np.array([2018,2019,2020,2021])
#üstte satişlarda 3 satır 4 sutun var şubeler 3 oldugu için satırları ifade ediyor yillarda sutunlari ifade ediyır
plt.subplot(1,3,1)
ankara_grafik=plt.bar(x=yillar,
        height=satislar[0],
        width=0.8,
        label="Ankara",
        color="green")
plt.bar_label(container=ankara_grafik,labels=satislar[0],label_type="center")
plt.legend()
plt.xticks(yillar,yillar)#araya küsüratlı sayıları koymasın diye
plt.title("ankara satış verileri")
plt.subplot(1,3,2)
istanbul_grafik=plt.bar(x=yillar,
        height=satislar[1],
        width=0.8,
        label="İstanbul",
        color="orange")
plt.bar_label(container=istanbul_grafik,labels=satislar[1],label_type="center")
plt.legend()
plt.xticks(yillar,yillar)#araya küsüratlı sayıları koymasın diye
plt.title("istanbul satış verileri")
plt.subplot(1,3,3)
izmir_grafik=plt.bar(x=yillar,
        height=satislar[2],
        width=0.8,
        label="İzmir",
        color="red")
plt.bar_label(container=izmir_grafik,labels=satislar[2],label_type="center")
plt.legend()
plt.xticks(yillar,yillar)#araya küsüratlı sayıları koymasın diye
plt.title("izmir satış verileri")
plt.show()















"""
🔎 Parametreler:

container=ankara_grafik

plt.bar() çalıştırınca dönen şey bir BarContainer nesnesi oluyor.

Yani çubukların hepsini bir listede tutuyor. İşte ankara_grafik bu.

bar_label hangi çubukların üzerine yazı yazacağını buradan anlıyor.

labels=satislar[0]

Çubukların üzerine yazılacak metinler (etiketler).

Mesela [120, 90, 150] gibi bir liste verirsen, her çubuğun üzerine o değer yazılır.

Burada satislar[0] demek, satislar dizisinin ilk satırını/ilk listeyi alıyorsun.

label_type="center"

Etiketin çubuk üzerinde nereye yazılacağını belirler.

Seçenekler:

"center" → Etiket çubuğun ortasına yazılır.

"edge" → Etiket çubuğun üst (veya alt) kenarına yazılır.
"""
