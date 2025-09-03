import pandas as pd
import numpy as np
import openpyxl
import lxml
veriler=[
    ["Türkiye","Aydın","Fırın",7500],
    ["ABD","Washington","DVD-Video",18600],
    ["İspanya","Barcelona","Kuru Süpürgeler",3800],
    ["İspanya","Madrid","Vantilatör",17000],
    ["İspanya","Madrid","LCD-TV",3280],["Çin","Shangai","Şofben",1480],
    ["Türkiye","Balıkesir","Setüstü Ocak",7800],
    ["İngiltere","Manchester","Çamaşır Makinesi",14800],
    ["İngiltere","Londra","Duvar Tipi",5800],
    ["İspanya","Madrid","Halı Yıkama Makineleri",6800],
    ["Çin","Tianjin","Televizyon",5870],
    ["İspanya","Barcelona","Fırın",2600],
    ["İspanya","Madrid","Motorola",7840]
]

df=pd.DataFrame(data=veriler,columns=["Ülke","Şehir","Ürün","Tutar"],index=range(10001,10014))
df.index.name="Sıra"
df.columns.name="Bilgiler"
print(df)
sozluk={#yeni isimler atamak istersek bu yapıyı kullanıcaz
    "Ülke":{"İngiltre":"Birleşik Krallık",
            "ABD":"Amerika ",
            "Türkiye":"Türkiye Cumhuriyeti"},
    "Ürün":{
        "Setüstü Ocak":"Ocak",
        "DVD_Video":"DVD",}
}
df=df.replace(sozluk)
print(df)
#şimdi üsteki işlemi birde liste üreteciyle yapalım
liste=["Birleşik Krallık" if eleman=="İngiltere" else eleman for eleman in df["Ülke"]]
print(liste)
df["Ülke"]=liste
print(df)
df.loc[:,"Adet"]=[sayi for sayi in range(len(df))]#yeni bir sutun ekleme
print(df)
df.loc["İspanya","Adet"]=0#yeni sutun ekleme
print(df)
"""
df=df.reset_index().set_index("Ülke")
#ülkesi ispanya olanı  adet sutununu şuna cevir tarzı bişe yapalım
df.loc[["İspanya","Birleşik Krallık"],"Adet"]=0#ispanyanın adetini sıfır yap dedik yapılmadı önce ülkeyi index olarak atamalıyız üste yapıyorum bunu yapınca komut calıştı
print(df)
"""
"""
#ikinçi yol
flt=(df["Ülke"]=="İspanya")|(df["Ülke"]=="Birleşik Krallık")
df.loc[flt,"Adet"]=0
print(df)
"""
#üçüncü yol
liste=[(eleman=="Birleşik Krallık" or eleman=="İspanya") for eleman in df["Ülke"]]
print(liste)
df.loc[liste,"Adet"]=None
print(df)
#nan olan satır ve sutunları sil
flt=(df["Adet"].isna())
df=df.loc[flt,:]
print(df)
print(
    df["Tutar"].sum()#tutarın toplanması
)
print(
    df["Tutar"].mean()#tutarın ortalaması
)
print(
    len(df["Tutar"])#tutar sutunu kaç tane
)
print(
    set(df["Ülke"])#aynı ülke olanları sadece birkez yaz
)






