import pandas as pd
import numpy as np
import openpyxl as xl
from numpy.ma.extras import column_stack

Excel_Dosyası=pd.ExcelFile(r"/Users/nurgulkilic/Downloads/sirket_bilgileri (1).xlsx",engine='openpyxl')
print(
  Excel_Dosyası.sheet_names
)

veriler=pd.read_excel(r"/Users/nurgulkilic/Downloads/sirket_bilgileri (1).xlsx",engine='openpyxl',sheet_name=0)
print(veriler)
df=pd.DataFrame(data=veriler)
print(df)
#son kısımalarda nan var demekki bir satırdan sonra sorun cıkmış bu satır nerde onu bulalım
print(
    df.loc[:51:]
)#51 de sonra hata cıkmış
#içerigi nan olanlar için pythonda şöyle bişeler yapıyoruz altta
print(
    list(df["Satış Toplamı"].isna())
)
flt=~(df["Satış Toplamı"].isna())#~bu işareti getirince nan ları kaldırdı filreledi
print(
    df.loc[flt,:]
) #flt yani filtreleme yaptığım kısımları getir
flt1=(df["Ülke"]=="İspanya")
print(
    df.loc[flt1,:]
)
print(
    df.loc[flt1,["Şehir","Ürün","Satış Toplamı"]]
)
sonuc=df.loc[flt1, ["Şehir", "Ürün", "Satış Toplamı"]]
toplam=sum(sonuc["Satış Toplamı"])
print(
    toplam#ispanyada yapılan satışların toplamı
)
print(
    set(sonuc["Ürün"])
)
urunler1=set(df["Ürün"])#ürünleri sete cevirdim
urunler=list(urunler1)#ürünleri listeye cevirdim
urun_satislari=dict()
for urun in urunler:
    flt=(df["Ürün"]==urun)
    sonuc=df.loc[flt,:]
    urun_satislari[urun]=sum(sonuc["Satış Toplamı"])
print(urun_satislari)
sonuc=pd.DataFrame(data=urun_satislari,index=[0]).T
print(sonuc)
#sonuc.to_excel("dosya yolu") ile excele yazdırıyoruz






print("-"*100)