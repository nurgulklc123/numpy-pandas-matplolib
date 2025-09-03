"""
Çubuk grafikler için plt.bar() komutu kullanılır. Temel parametreleri ise aşağıdaki gibidir:
plt.bar(x, height, width, bottom)
x: x eksenine girilecek olan verilerdir. Oluşturulacak olan çubukların x eksenindeki yerini ifade eder.
height: Çubukların yükseklikleridir. dikey olarak ne kadar uzayacakları
width: Çubukların genişlikleridir. x ekseni ile aynı ölçü biriminden oluşur. Girilmesi zorunlu değildir.
bottom: y ekseninin en altta hangi değerden başlayacağını ifade eder. Eğer bu parametre girilmezse bu durumda sıfır noktasından başlar.
Bu parametreler, temel parametreler olup diğer renk vb. parametreler ise burada da geçerlidir. Diğer parametreler aşağıdaki gibidir:
color: Çubukların renkleridir.
edgecolor: Çubukların dış kısmının rengidir.
linewidth: Şubuk dışındaki çizgilerin kalınlığıdır.
tick_label: x ekseninde her çubuğu tanımlayan ifadelerdir. Liste olması tercih edilir.
label: Gösterge (Legend) içerisine yazılacak ifadelerdir.
"""
import matplotlib.pyplot as plt
import numpy as np
x=[1,2,3]
urunler=["elma","armut","portakal"]
satis_adetleri=[10,15,12]
genislik=0.8
taban=5
renkler=["green","yellow","red"]
cizgi_renkleri=["red","deeppink","greenyellow"]
plt.bar(x=x,
        height=satis_adetleri,
        width=genislik,
        bottom=taban,
        color=renkler,
        edgecolor=cizgi_renkleri,
        linewidth=10, #cizgi renklerinin kalınlıgı
        tick_label=urunler,#x ekseninde gösterilecek veriler
        label="satış bilgileri",

)
plt.legend()
plt.title("satış bilgileri")
plt.grid()
plt.show()
plt.barh(y=x,width=satis_adetleri,height=genislik,tick_label=urunler)#grafiği düşey cizmek için x ler y ler yer degiştiriyor parametreler yer degiştirir
plt.show()
grafik=plt.bar(x,satis_adetleri)
plt.bar_label(container=grafik,labels=satis_adetleri)#grafik adında degişken tanımlayıp bar_label kullanırsak cubukların üzerine hangi yüksekllikte oldgunu yazdirabiliriz
plt.show()


