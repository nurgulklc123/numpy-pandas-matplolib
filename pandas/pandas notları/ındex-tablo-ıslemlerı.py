import pandas as pd
import numpy as np
import openpyxl
import lxml
"""
veriler=[
    ["Ahmet Uzun",41,"Almanya",9.2],
    ["veli Kısa",44,"İtalya",8.7],
    ["Ayşe Halıcı",29,"Fransa",8.1],
    ["Fatma Kara",28,"Almanya",8.8]
]
df=pd.DataFrame(data=veriler,columns=["Adı ve Soyadı","Yaşı","Ülke","puan"])
df.index.name="Numara"
df=df.reset_index().set_index("Adı ve Soyadı")#numara indexsini resetledik sutuna dönüştü adı ve soyadı index yaptı
df=df.drop(columns="Numara")#Numara indexsini siildi
print(df)
print(#ahmet uzun ile ayşe halıcı arasındaki
    df.loc["Ahmet Uzun":"Ayşe Halıcı",:]
)
#yeni bir sutun ekleme
df.loc["Ahmet Uzun","Km"]=100#km diye bi sutun ekledi
print(df)
df.loc["Ahmet Uzun","puan"]=50#var olan sutundaki degeride degiştirebiliriz
print(df)
df.loc[:,"Km"]=100#bütün hepsinide yazabiliriz
print(df)
df=df.reset_index().set_index(["Adı ve Soyadı","Ülke"])#iki tane index tanımladık neden bunu yaptık dersen aynı izimde birden fazla kişi olabilir bide ülkesine bakarım
print(df)
print(
    df.loc[("Ahmet Uzun","Almanya"),:]#iki indeksi beraber yazmalısın bilgilerin verdi
)
df=df.reset_index()
df.index.name="Numara"
print(df)
print(
    df.loc[:,"Ülke"].isin(["Almanya"])#bu method içerisinde almanya olan ülkeleri getirir
)
flt= df.loc[:,"Ülke"].isin(["Almanya"])
print(
    df.loc[flt,:]
)
#isin() methodunu unutursan liste üreteci kullanabilirsin
flt=[True if "Almanya"in eleman else False for eleman in df["Ülke"]]
print(
    df.loc[flt,:]
)
"""
hava_sicakliklari={
       "Ankara":[17.5,25.2,18.1],
       "İstanbul":[19.5,24.2,16.1],
       "İzmir":[16.1,21.3,17.7],
       "Adana":[14.3,22.0,16.0],
       "Mersin":[15.2,23.1,15.0]
}
df=pd.DataFrame(data=hava_sicakliklari,index=["Sabah","Öglen","Akşam"])
df.index.name="Günün Saatleri"
df.columns.name="Şehirler"
print(df)
#sabah saatlerinde sicaklığı 16 yı gecen şehirleri bulmaya calışalım
flt=(df.loc["Sabah",:])>=16#sutunlara göre filtreleme oluşturduk
print(flt)
print(
       #df.loc[flt,:] burada hata verdi cünkü bn filtrelemeyi sutunlara göre yapıyorum
)
print(
       df.loc[:,flt]#tüm satırları ve flt ye uyan sutunları
)
print(
       df.loc["Sabah",flt]#sabah satırının flt ye uyan sutunları
)







