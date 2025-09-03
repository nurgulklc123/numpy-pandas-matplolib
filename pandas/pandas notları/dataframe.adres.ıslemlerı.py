import pandas as pd
calisanlar=[
    ["P1000","Abdullah Kaya","Pazarlama",16674],
    ["B1001","Addulselam Ozarslan","bilgi işlem",23661],
    ["Y1002","Ahmet Aras","yçnetim",27413],
    ["F1003","Ahmet demirkol","Finans",26526],
    ["Y1004","Ahmet turunç","Yönetim",24087],
    ["M1005","Ali riza kildeş","muhasebe",21800],
    ["F1006","Asım dursun","Finans",23494],
    ["B1007","atalay gencel","bilgi işlem",26994],
    ["P1008","Aydın tarı","pazarlama",15351],
    ["İ1009","cüneyt güçün","İnsan kaynakları",15963],
    ["F1010","Damla fidan","finans",26774],
    ["P1011","deniz berkay çiçek","pazarlama",19667],
    ["B1012","deniz arıkboğa","bilgi işlem",27246],
    ["İ1013","elif aslan","insan kaynakları",26516],
    ["Ü1014","emine torun","üretim",18236],
]
df=pd.DataFrame(data=calisanlar,columns=["calışan numarası","adı ve soyadı","departman","maaş"])
print(df)
print("-"*100)

print(
    df.loc[4:10,"adı ve soyadı":"departman"]# 4 ile 10 arası satırlar ve tüm sutunlar 4 ve 10 dahil adı ve soyadından departmana kadar
      ) # ilk parametre satırları ikinci parametre sutunları veriyor
print("-"*100)
print(df.loc[0,"adı ve soyadı"]
      )
print("-"*100)

print(df.loc[0,:])#0 ındı satırın tüm bilgilerini verir
print("-"*100)

print(df.loc[3:6,:])
print("-"*100)

print(df.loc[[9,5,1,0],["maaş","adı ve soyadı"]]) #index numarası 9 5 1 ve 0 ı istiyorsa küçük listeye cevireceksın
print("-"*100)

print(
    df.loc[0]
)
print("-"*100)

print(
    df.loc[[2,5,1,1,1,1]]
)
print("-"*100)

print(
    df.loc[:,:][::-1]# siralamayı tersine cevirdi
)
print("-"*100)

print(
    df.iloc[1:4,0:2] # 4 dahil degil 2 de dahil degil
)
print("-"*100)

print(
    df.iloc[:,0]#bütün satırlar ve sadece sıfırncı sutun 
)


