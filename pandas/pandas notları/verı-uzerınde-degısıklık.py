import pandas as pd
import numpy as np
import openpyxl
"""
veri_kumesi=[
    [5000,"cep telefonları","mağaza","istanbul","mevcut müşteri"],
    [14571,"küçük ev aletleri","bayi","istanbul","yeni müşteri"],
    [500,"elektronik","mağaza","istanbul","mevcut müşteri"],
    [15000,"küçük ev aletleri","mağaza","istanbul","mevcut müşteri"],
    [4623,"beyaz eşya","mağaza","izmir","mevcut müşteri"],
    [8721,"beyaz eşya","mağaza","ankara","yeni müşteri"],
]
df = pd.DataFrame(data=veri_kumesi,columns=["tutar","ürün adı","satış kanalı","şehir","müşteri türü"],
                  index=["a","b","c","d","e","f"])

print(df)
print("-"*100)

print(
    df.loc["c":"f","tutar":"satış kanalı"][::-1]#son kısım siralamayı terse çeviriyor
)
print("-"*100)

print(
    df.loc[["c","f","a"],["tutar","şehir"]]
)
print("-"*100)

print(
    df.index
)
print("-"*100)

satir=[sayi**2 for sayi in range(6)] # 6 tane sayının karelerini ata
print(satir)
df=pd.DataFrame(data=veri_kumesi,columns=["tutar","ürün adı","satış kanalı","şehir","müşteri türü"],index=satir)

df.index.name ="satış numarası"#satırlarıma isim verdim
df.columns.name="ürün bilgileri"#sutunlara isim verdim

print(df)
print("-"*100)

sirali_df=df.sort_values(["tutar"],ascending=True)#bilgilerimi siralıyorum küçükten büyüğe true diyince false diyince büyükten küçüğe siralıcak
print(sirali_df)
print("-"*100)

satis_sıralama_df=df.sort_values(["şehir","müşteri türü"],ascending=False)
print(satis_sıralama_df)
print("-"*100)

ydf=df.drop(columns=["tutar","şehir"]) # silmek istedigimiz zaman bu yapı kullanılır
print(ydf)
print("-"*100)

ydf=df.rename(columns={"şehir":"satış merkezi","tutar":"satış tutarı"}, index={"a":1000,"b":1001})
print(ydf)
print("-"*100)

ydf=df.T#satırları sutunlara sutunlarıda satırlara cevir demek istiyor
print(ydf)
print("-"*100)
"""
satis_verileri={
    "dönem":["ocak","şubat","mart","nisan","mayıs","haziran","temmuz","ağustos","eylül","ekim","kasım","aralık"],
    "net satişlar":[7030,8221,6544,10359,7779,13256,7994,8995,10489,13253,10536,13058],
    "kar":[1226,1444,1896,1945,1214,1707,2000,1256,2895,1452,1503,3047]
}
df=pd.DataFrame(data=satis_verileri).set_index("dönem")# dönemi başlık olarak atadı
print(df)
print("-"*100)

ydf=df.T#satırlarla sutnların yeri degişti
print(ydf)
print("-"*100)




