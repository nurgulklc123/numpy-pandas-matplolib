import pandas as pd
import numpy as np
import openpyxl
satis_verileri={
    "dönem":["ocak","şubat","mart","nisan","mayıs","haziran","temmuz","ağustos","eylül","ekim","kasım","aralık"],
    "net satişlar":[7030,8221,6544,10359,7779,13256,7994,8995,10489,13253,10536,13058],
    "maliyetler":[5804,6777,4648,8414,6565,11549,5994,7739,7594,11801,9033,10011],
    "kar":[1226,1444,1896,1945,1214,1707,2000,1256,2895,1452,1503,3047]
}
df=pd.DataFrame(data=satis_verileri)
print(df)
print("-"*100)

sonuc=df.loc[[True,False,True,False,True,False,True,False,True,False,True,False],[True,True,False,False]]#true olarak yazdıklarını gösteriyor false olarak yazdıklarını göstermiyor
print(sonuc)
print("-"*100)
#liste üreteci kullanarak filtreleme işlemi yaptık
liste=list(df["net satişlar"])
filtrelenmis_liste=[True if eleman >=10_000 else False for eleman in liste]# eger elemaan 10 bini geciyorsa true yazdır
print(filtrelenmis_liste)
print("-"*100)

sonuc1=df.loc[filtrelenmis_liste,:]#loc aslında istedigimiz sutuna ve satıra erişmemizi sağlıyor
print(sonuc1)
print("-"*100)

veriler= pd.read_excel(r"/Users/nurgulkilic/Desktop/pandas/pandas veriler/Pivot_Tablo.xlsx")
df=pd.DataFrame(data=veriler)
print(df)
print("-"*100)

print(df.columns)

liste=list(df["Satış Merkezi"])#dataframdeki satış merkezini listeye ceviricek ve bunu bana gösterecek
print(liste)
filtre=[True if eleman=="İstanbul" else False for eleman in liste]#eger istanbula eşitse true yaz degilse false yaz
print(filtre)

print(
    df.loc[filtre,["Tutar"]]#istanbul olanların hepsini getirdi ve sutun olarak tutarları istedigimin için onuda getirdi
)
print("-"*100)

liste1=list(df["Müşteri"])#dataframedeki müşterileri listeye cevirdim ve bunu dataframde göstericem
print(liste1)
filtre1=[True if eleman=="Yeni Müşteri"else False for eleman in liste1]
print(filtre1)
print(#bak sadece yeni müşterileri satırlarını gösterdi
    df.loc[filtre1,:]
)
print("-"*100)



#pandas kütüphanesi kullanarak filtreleme işlemi yapmayı ögrenelim
eriler= pd.read_excel(r"/Users/nurgulkilic/Desktop/pandas/pandas veriler/Pivot_Tablo.xlsx")
df=pd.DataFrame(data=veriler)
print(df)
flt=(df["Satış Merkezi"]=="İstanbul")#satış merkezinin istanbula olanlarını gösteriyır
print(flt)
print(
    df.loc[flt,["Tutar"]]#sadece istanbul olanlarının  tutarını gösterdi
)
print("-"*100)
flt1=(df["Satış Merkezi"]=="Ankara") & (df["Tutar"]>=20_000)# ankara olanlar ve tutuarı 20.000 ve üzeri olan
print(flt1)
print(
    df.loc[flt1,:]

    )
print("-"*100)

flt2=(df["Satış Merkezi"]=="İstanbul") | (df["Tutar"]>=10_000) #satış merkezi istanbul YADA  20.000 üzer, olanları göster
print(flt2)
print(
    df.loc[flt2,:]
)
print("-"*100)

flt3=(df["Tarih"]>="2010-01-01") & (df["Tarih"]<="2010-06-30")
print(flt3)
print(
    df.loc[flt3,:].sort_values(["Tarih"],ascending=True)#küçükten büyüğe sıraladı
)






