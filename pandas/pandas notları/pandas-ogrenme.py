
import pandas as pd
df = pd.DataFrame()#dataframe dedigimiz şey veri tablosudur excel tablosuna benzer
print(df)#columns(sutun) index(satır)
liste =list(range(100,500))
df =  pd.DataFrame(data=liste)
print(df)# sutuna isim vermediğimiz için kendisi sıfır verdi



import pandas as pd
veriler = [["Ali",10],
           ["veli",21],
           ["hasan",12],
           ["osman",11]
           ]
sutunlar=["adı","yaşı"]#columnslar
satırlar=[5,6,7,8]# indexler
df = pd.DataFrame(data=veriler,columns=sutunlar,index=satırlar)
print(df)


#verileri birde sözlük formatında yazalım
veriler = {
    "Adı":["ali","veli","hasan","osman"],
    "Yaşı":[10,21,12,11]
}
df=pd.DataFrame(data=veriler) #colums falan yazmadık cunkü bu bir sözlük oldugu için kendisi algılayacaktır
print(df)


#verilerim şöyle olursa;ana bir liste var ve elemNLrı birer sözlük
import pandas as pd
veriler = [{"adı":"ali","yaşı":10,"okulu":"bizim okul"},# nan digerleri boş
           {"adı":"veli","yaşı":21},
           {"adı":"hasan","yaşı":12},
           {"adı":"osman","yaşı":11}]
df=pd.DataFrame(data=veriler)
print(df)

import pandas as pd
veriler = [{"a":1,"b":2},{"a":5,"b":10,"c":20}]
df=pd.DataFrame(data=veriler,index=["satır1","satır2"],columns=["a","b"]) # sadece a ve b sutununu istiyorum diye onu verdi
print(df)