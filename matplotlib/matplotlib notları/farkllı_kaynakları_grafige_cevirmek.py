import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
satis_verileri={
    "Ankara": 1281510,
    "Antalya": 49576,
    "İstanbul": 3189434,
    "İzmir": 2205432,
    "Manisa": 25611,
    "Mersin": 91620
}

sehirler=list(satis_verileri.keys())
tutarlar=list(satis_verileri.values())
sehirler=sehirler[::-1] #baştan aşağı yer degiştiryor
tutarlar=tutarlar[::-1]
print(sehirler)
print(tutarlar)
grafik=plt.barh(y=sehirler,width=tutarlar)
plt.bar_label(container=grafik,labels=tutarlar)#üstüne yazmak için
plt.show()
#satış verilerimiz dataframe olsaydı nolurdu bide buna bakalım aşagıda
satis_verileri={
    "Ankara": 1281510,
    "Antalya": 49576,
    "İstanbul": 3189434,
    "İzmir": 2205432,
    "Manisa": 25611,
    "Mersin": 91620
}
df=pd.DataFrame(data=satis_verileri,index=["tutarlar"])
print(df)
print(
    df.loc[:,:]
)
grafik=plt.bar(x=df.columns,height=df.loc["tutarlar",:])
plt.bar_label(container=grafik,labels=df.loc["tutarlar",:],label_type="center")
plt.show()

