import pandas as pd
import openpyxl
import numpy as np
import lxml
#Aritmetik işlemler için hava sıcaklıklarını gösteren tablomuzu tekrar inceleyelim:
hava_sicakliklari={
     "Ankara":[17.5,25.2,18.1],
     "İstanbul":[19.5,24.2,16.1],
     "İzmir":[16.1,21.3,17.7],
     "Adana":[14.3,22.0,16.0],
     "Mersin":[15.2,23.1,15.0],}
df=pd.DataFrame(data=hava_sicakliklari,index=["Sabah", "Öğlen","Akşam"])
df.columns.name="Şehirler"
df.index.name="Günün Saati"
print(df)
df+1#bütün verileri bir ekledi
print(df)
df*=1.1
print(df)
df/=1.1
print(df)
df=round(df/1.1,2)#vrgülden sonra 2 basamagı yaz
print(df)
df2=df.loc[:,"Mersin"]+10
print(df2)
df.loc["Sabah",:]+=4
print(df)
df.loc[:,"Ankara"]+=4
print(df)
df.loc[:,"Ortalama"]=df.mean(axis=1) #bir dersen sutun olarak yazıyor
print(df)
df.loc["Ortalama",:]=df.mean(axis=0)#sıfır dersen sutun şeklinde ekliyor
print(df)
df.loc[:,"Toplam"]=df.sum(axis=1)
print(df)
df.loc["Toplam",:]=df.sum(axis=0)
print(df)
#toplam ve ortalamayı beraber yapınca iş karışıyor
df.loc[:,"Toplam"]=df.sum(axis=1)
df.loc[:,"Ortalama"]=df.loc[:,"Ankara":"Mersin"].mean(axis=1)
print(df)
df.loc["Toplam",:]=df.sum(axis=0)
df.loc["Ortalama",:]=df.loc["Sabah":"Akşam",:].mean(axis=0)
print(df)






