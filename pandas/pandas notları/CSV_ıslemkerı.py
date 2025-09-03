import pandas as pd
import numpy as np
import openpyxl
#csv dosyasından veri alıcaz noktalı virfülle veya tab tuşuyla ayrılmmışç dosyalardır
cvs_verileri=pd.read_csv(r"/Users/nurgulkilic/Downloads/ttb202206133.csv",delimiter="\t")
df=pd.DataFrame(data=cvs_verileri)
"""
pd.options.display.max_columns = 10#max 10 sutun göster dedik
pd.options.display.max_rows = 10#max 10 satır göster
"""
"""
'ISLEM TARIHI','ISLEM KODU','VALOR1','ISIN/KOD','AG. ORT.FIYAT/GETIRI'
"""

sonuc=df.loc[1:,['ISIN/KOD','AG. ORT.FIYAT/GETIRI']]#bütün satırları getir sutun olarakda digerlerini getir

print(sonuc)
#AG. ORT.FIYAT/GETIRI' bundaki nanları devre dışıı bırakalım
flt=~(df["AG. ORT.FIYAT/GETIRI"].isnull())
sonuc=sonuc.loc[flt,:]
pd.options.display.max_columns = 10
print(sonuc)
#içinde TRT gecenleri görmek istiyorum
flt=[True if "TRT"  in eleman else False for eleman in sonuc["ISIN/KOD"]]
sonuc=sonuc.loc[flt,:]
print(sonuc)
#TRT011025 01-10-25 bu bir tarih  bu tarihleri oluşturalım
import datetime
liste=[eleman.replace("TRT","") for eleman in sonuc["ISIN/KOD"]]#ısın koddaki trt kısmını kaldır
print(liste)
liste=[(eleman[:2],eleman[2:4],"20"+eleman[4:6]) for eleman in liste]#ayırdı tarihe cevrilmeyi bekliyor
print(liste)
tarihler=[datetime.datetime(int(yil),int(ay),int(gun)) for gun,ay,yil in liste]
#peki tamam tairhleri oluşturdu şimdi biz bu tarihleri nasıl olacakta sonuç adındaki dataframein içerisine aktaricaz
print(tarihler)
sonuc["Tarihler"]=tarihler#Tarihleri tarihlere ceviriyor yazıyor
print(sonuc)
#simdi tarihlere göre siralama yapsın
print(
    sonuc.sort_values(by="Tarihler")[::-1]#-1 büyükten küçüğe cevirdi
)





