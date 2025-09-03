import matplotlib.pyplot as plt
pay=[15,32,15,75,45]
musteri_adi=["Ahmet Uzun","Veli Kısa","Fatma Kara","Ayşe Beyaz","Hüseyin Gün"]



etiket=[musteri_adi[sayi]+":"+str(pay[sayi])+ "adet" for sayi in range(5)]
print(etiket)
plt.pie(pay,labels=etiket,)

veriler=[30,20,15,25,10]
isimler=["Ankara","İstanbul","İzmir","Adana","Mersin"]
mesafe=[0.01,0,0,0.04,0.2]
plt.pie(x=veriler,labels=isimler,explode=mesafe,autopct="%.f%%",colors=["r","b","g","orange","purple"]) # explode merkesten ne kadar uzak olucak autopct->yüzdelik dilimi yazdiriyor dilimin içine
plt.show()

