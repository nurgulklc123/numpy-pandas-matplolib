import pandas as pd
import numpy as np
import openpyxl
dosya=open(r"/Users/nurgulkilic/Downloads/txt_dosyalar/satislarrtxt.txt",encoding="latin1")
veri=dosya.read()
dosya.close()
print(veri)
print("-"*100)

a=veri.split("\n")#splitle /n kısmından ayır hepsini
print(a)
print("-"*100)

liste=[eleman.split("\t") for eleman in a]#a nın içerisindeki elemanları al listeye cevir
print(liste)
print("-"*100)

df=pd.DataFrame(data=liste)#bŞLIĞI SIFIR VE BİR VERDİ AMA BAŞLIK ÜRÜN VE FİYATTIR asagıdaki işlemi yaocam
print(df)
print("-"*100)

df=pd.DataFrame(data=liste[1:],columns=["Ürün","Fiyat"]).set_index("Ürün")#sıfırndan başlamadı  briinci sutundan başladı ve indexi ürün diye atadık
print(df)
print("-"*100)

dosya1=open(r"/Users/nurgulkilic/Downloads/txt_dosyalar/satislar.txt",encoding="windows-1254")
veri1=dosya1.read()
dosya1.close()
"""
#ilk 20 satırı yazdıralım
for sayi in range(20):
    print(dosya1.readline())
dosya1.close()
"""
satirlar=veri1.split("\n")
print(len(satirlar))
liste=[eleman.split("-") for eleman in satirlar]#cizgi bizim ayracimiz eleman for eleman i# n satirlar aslında bir kalıp
print(
    liste[:20]#ilk 20 satırı  liste şeklinde yazdırdı
)
df=pd.DataFrame(data=liste[1:20],columns=["Tarih","Ülke","Şehir","Ürün"]).set_index("Tarih")
#bu listeyi dataframe cevirdik
print(df)
print("-"*100)
print(
    len(df)
)
print(
    set(df["Ülke"])#sete cevirmemin nedeni tekrar eden varsa siler
)
print(
    df.info()
)



