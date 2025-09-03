import numpy as np
import matplotlib.pyplot as plt
d1=[34,56,12,89,67]#a takımı birinci dönem-> 34, b-> 56 ,c-> 12, d-> 89, e-> 67
d2=[12,56,78,45,90]#ikinci dönem
d3=[14,23,45,25,89]#üçüncü dönem
x=np.arange(5)# 5 takım oldugu için böyle yaptık
print(x)
genislik=0.2 # takımlar d1 d2 d3 te 0.6 lık yer kaplar mesela biri geçmicek sekilde olcak 0.3 te diyebiliriz takım arasında 0.1 mesafe olur
plt.bar(x=x-0.25,height=d1,width=genislik,color='cyan',label="dönem1")
plt.bar(x=x,height=d2,width=genislik,color='orange',label="donem 2")
plt.bar(x=x+0.2,height=d3,width=genislik,color='green',label="donem 3")
#x lerin yanına 0.2 yazmamızın sebebi grafikler üst üte gelmesin diye cubuk genişliği 0.2 iken sen o.25 koyarsan cubuklar arası azda olsa boşluk oluşur
plt.xticks(x,["takım A","takım B","takım C","Takım D", "Takım E"])
plt.xlabel("Takımlar")
plt.ylabel("Sonuçlar")
plt.title("dönemsel takım sonuçları")
plt.legend()
plt.show()
#üst üste cubuk grafikler
d1=np.array([34,56,12,89,67])#a takımı birinci dönem-> 34, b-> 56 ,c-> 12, d-> 89, e-> 67
d2=np.array([12,56,78,45,90])#ikinci dönem
d3=np.array([14,23,45,25,89])#üçüncü dönem
x=np.arange(5)# 5 takım oldugu için böyle yaptık
print(x)
genislik=0.8 # takımlar d1 d2 d3 te 0.6 lık yer kaplar mesela biri geçmicek sekilde olcak 0.3 te diyebiliriz takım arasında 0.1 mesafe olur
plt.bar(x=x,bottom=0,height=d1,width=genislik,color='cyan',label="dönem1")
plt.bar(x=x,bottom=d1,height=d2,width=genislik,color='orange',label="donem 2")#böyle d1 d2 toplayamazsın bunlarrın calışması için numpy array olması gerekli
plt.bar(x=x,bottom=d1+d2,height=d3,width=genislik,color='green',label="donem 3")
#x lerin yanına 0.2 yazmamızın sebebi grafikler üst üte gelmesin diye cubuk genişliği 0.2 iken sen o.25 koyarsan cubuklar arası azda olsa boşluk oluşur
plt.xticks(x,["takım A","takım B","takım C","Takım D", "Takım E"])
plt.xlabel("Takımlar")
plt.ylabel("Sonuçlar")
plt.title("dönemsel takım sonuçları")
plt.legend()
plt.show()


