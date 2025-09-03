#dataframe 2 boyutlu satır ve sutun
import pandas as pd
import numpy as np
import openpyxl
import lxml
veriler=[
    ["Ahmet Uzun",41,"Almanya",9.2],
    ["Veli Kaya",44,"İtalya",8.7],
    ["Ayşe Halıcı",29,"Fransa",8.1],
    ["Fatma Kara",28,"Almanya",8,8]
]

df=pd.DataFrame(veriler)
print(df)
print("-"*100)

seri=pd.Series(veriler)
print(seri)#tek sutuna atadı
print("-"*100)
