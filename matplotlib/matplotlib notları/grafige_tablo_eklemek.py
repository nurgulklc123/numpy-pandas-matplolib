#rowlabels=satır isimleri
#collabels=sutun isimleri burası bir liste olmak zorunda
#cellText=hüçre metinleri burası iki boyutlu bir liste olmak zorunda
import numpy as np
import matplotlib.pyplot as plt
satis_verileri={
    "Ankara": 1281510,
    "Antalya": 49576,
    "İstanbul": 3189434,
    "İzmir": 2205432,
    "Manisa": 25611,
    "Mersin": 91620
}

sehirler=list(satis_verileri.keys())
tutarlar=list(satis_verileri.values())
sehirler=sehirler[::-1] #baştan aşağı yer degiştiryor
tutarlar=tutarlar[::-1]

grafik=plt.bar(x=sehirler,height=tutarlar)
plt.bar_label(container=grafik,labels=tutarlar)#üstüne yazmak için
plt.table(rowLabels=["tutarlar"],colLabels=sehirler,cellText=[tutarlar])#celltext e köşeli parantez koyduk cünkü iki boyutlu olmak zorunda
plt.xticks([])#eksendeki şehirler yazıları kayboldu cünkü tabloyla cakışıyordu bunuda xticks sağladı
plt.show()

#cellText iki boyutlu olmak zorunda
print(tutarlar)#bak dikkat edersen liste şeklinde tek boyutlu verdi
print([tutarlar])#bak böyle yapınca iki boyutlu bir diziden oluştu bir satır 6 sutundan oluştu

