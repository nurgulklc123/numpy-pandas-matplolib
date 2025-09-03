import pandas as pd
import numpy as np
import openpyxl

veriler= pd.read_excel(r"/Users/nurgulkilic/Desktop/pandas/pandas verileri/Pivot_Tablo.xlsx")

df=pd.DataFrame(data=veriler)
print(df)
print("-"*100)

df=pd.DataFrame(data=veriler,columns=["Tarih","Tutar"],index=[1,2,3,4,])
print(df)
print("-"*100)

print(
    sum(df["Tutar"])
)
print("-"*100)

print(#kaç satır kaç sutundan oluştugunu gösteriyor
    df.info
)
print("-"*100)

print(# numpy kütüphanesiyle tutarın ortalamasını hesaplıyor
    np.average(
        df["Tutar"])
)
print("-"*100)

print(
    df.columns
)
print("-"*100)

print(
    df.index
)
print("-"*100)

print(# veri türünü verir
    df["Tutar"].dtype
)
print("-"*100)
print(
    df["Tarih"].dtype
)
print("-"*100)


#YENİ BİR UYGULAMAYA GECİYORUZ
veri_kumesi=[
    [5000,"cep telefonları","Mağaza","İstanbul","Mevcut müsteri"],
    [14571,"küçük ev aletleri","bayi","istanbul","yeni müşteri"],
    [15000,"elektronik","mağaza","istanbul","mevcut müşteri"],
    [4623,"beyaz eşya","mağaza","izmir","mevcut müşteri"],
    [8721,"beyaz eşya","mağaza","ankara","yeni müşteri"],
]
veri=pd.DataFrame(data=veri_kumesi,columns=["Tutar","Ürün adı","satış kanalı","satış merkezi","müşteri türü"],index=[1000,1001,1002,1003,1004])#df yerine veri yazdık farketmez
print(veri)
print("-"*100)
print(
    veri.info()
)
print("-"*100)
