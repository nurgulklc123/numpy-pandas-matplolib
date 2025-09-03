import numpy as np
from matplotlib import pyplot as plt

x=np.linspace(-2*np.pi,+2*np.pi,100)
y=np.sin(x)
plt.plot(x,y,
         color="red",
         linestyle="--",#cizgi stili
         linewidth=1,#cizginin kalınlığını veriyor
         marker="d",#belli başlı noktaların işaretini alıyor
         markerfacecolor="blue", #markerin rengi
         markeredgecolor="black",#markerin kenar renkleri
         markeredgewidth=2,#markerin kenar kalınlıkları
         markersize=8,
         label="sinx"#label dedigimiz şey aslında grafigin etiketi ne anlama geldigini söylüyor
 )

plt.legend(loc="best"#en iyi yeri sen belirle demek
 )
plt.plot(x,np.cos(x))#cos(x) grafinide böyle üzerine cizer
plt.show()

"""
color: Çizgi rengidir.
    k   : siyah (black)
       b   : mavi (blue)
          c   : deniz mavisi rengi (cyan)
              g   : yeşil (green)
                  m   : magenta rengi (magenta)
                     r   : kırmızı (red)
                        w   : beyaz (white)
                            y   : sarı (yellow)
Dikkat: Yukarıdaki renklerin doğrudan İngilizce adlarını da girebilirsiniz. 
red, green, blue, yellow vb. tüm isimler geçerlidir. 
Hatta burada olmayan isimler de denenebilir. 
----------------------------------------------------------------
linestyle: Çizginin stilini verir. 
    -.  : noktalı çizgi (dash-dot line)
       –-   : kesik çizgi (dashed line)
          :   : noktalı çizgi (dotted line)
              -   : düz çizgi (solid line)
Ayrıca linestyle parametresi için İngilizce kelimeler de kullanabilirsiniz:
"solid", "dotted", "dashed", "dashdot" gibi bir çok parametre vardır. 


-----------------------------------------------------------------
linewidth: Çizgi kalınlığıdır.
-----------------------------------------------------------------
marker: İşaretçi türüdür. 
o: Çember (Yuvarlak)
x: x işareti
D: Dörtgen (diamond)
d:thin_diamond
h: Altıgen (hexagon)
H: hexagon2 marker
p: Başgen (pentagon)
+: + İşareti (plus).: Nokta (dot)
,: pixel marker
s: Kare (square)
*: Yıldız (star)
v: Aşağı yönlü üçgen (down triangle)
<: Sol yönlü üçgen (left triangle)
>: Sağ yönlü üçgen (right triangle)
^: Yukarı yönlü üçgen (up triangle)
1: tri_down marker
2: tri_up marker
3: tri_left marker
4: tri_right marker
|: vline marker
_: hline marker

-----------------------------------------------------------------
 markerfacecolor: İşaretçi rengi
 -----------------------------------------------------------------
 markeredgecolor: İşaretçi kenar rengi
 Renk kodları burada aynı şekilde geçerlidir.
 -----------------------------------------------------------------
 markeredgewidth veya mew: İşaretçi kenar genişliği
 -----------------------------------------------------------------
 markersize veya ms: İşaretçinin boyutu
plt.legend(loc="center left")      #Göstergenin grafiğe eklenmesi için bu komut kullanılmıştır.
loc parametresi ilgili göstergenin grafik içindeki konumunu verir. 'best' ifadesi en uygun yeri ifade eder.
'best'		: En uygun konum. Metin yerine 0 da geçerlidir. 
'upper right'	: Sağ üst (1)
'upper left'	: Sol üst (2)
'lower left'	: Sol alt (3)
'lower right'	: Sağ alt (4)
'right'		: Sağ (5)
'center left'	: Sol orta (6)
'center right'	: Sağ orta (7)
'lower center'	: Alt orta (8)
'upper center'	: Üst orta (9)
'center'	: Orta (10)
Burada kodları ezberlemek gerekmemektedir. 
Konumu sayıları deneyerek atamak daha makul olabilir. Her halükarda 'best' kullanmak da makuldür. Ayrıca parantezin içi boş bırakılırsa bu 'best' olarak algılanır. 
"""