import pandas as pd
import numpy as np
import openpyxl
veriler= pd.read_excel(r"/Users/nurgulkilic/Desktop/pandas/pandas veriler/Pivot_Tablo.xlsx")
df=pd.DataFrame(data=veriler)
print(df)
print(df.columns)
flt=(df["Ürün Türü"]=="Cep Telefonları")#ürün türü cep telefonları olanlara true diyor olmayanlara false diyor
print(flt)
sonuc=df.loc[flt,["Ürün Türü","Tutar"]]
print(sonuc)
print("-"*100)

flt1=(df["Satış Kanalı"]=="Bayi") & (df["Tutar"]>=10.000) & (df["Tutar"]<=20.000) # satış kanalı bayi olan ve 10 bin üzerindekileri 20.000 altında
print(flt1)
sonuc1=df.loc[flt1,["Satış Merkezi","Tutar","Satış Kanalı"]] #bayi ve 10 bin 20 bin arası olan verilerin satış merkezi kanalı ve tutarı gösteriyor
print(sonuc1)
print("-"*100)
