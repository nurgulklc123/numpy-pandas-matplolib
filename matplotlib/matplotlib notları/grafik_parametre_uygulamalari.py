"""
1. -10 ve +10 arasında y=x^2+2x-10 grafiğini çiziniz.
2. Grafik çizgisinin renk kodları olarak şu renk kodlarını sırasıyla deneyiniz: b, g, r, c, m, y, k, w
Bu işlemi yaparken her seferinde color="b" gibi tüm kodu yazınız. El alışkanlığı kazanmak açısından bunu yapınız.
Ayrıca renk kodu girmezseniz nasıl bir renk atadığına da dikkat edin.
3. linestype parametresi için de sırasıyla '-', '--', '-.' ve ':' kullanın. Yine bunu da uzun yazın. Eğer bu parametre kullanılmazsa düz çizgi olacaktır.
4. marker parametresi için şu işaretleri sırasıyla deneyiniz: "o" "x" "D" "d" "h" "H" "p" "+" "."  "," "s" "*" "v" "<" ">" "^" "1" "2" "3" "4" "*" "|"  "_"
5. markerfacecolor ve markeredgecolor için renk atayınız.
6. markersize (ms) ve markeredgewidth (mew) için bir değer giriniz.
7. label parametresi giriniz.
7. plt.legend(loc=0) için rakamları kullanarak konumu belirleyiniz. Bunun için 0-10 arası tüm sayıları deneyiniz.
"""
import numpy as np
import matplotlib.pyplot as plt
x=np.linspace(-10,10,30)
y=x**2+2*x-10
print(
    x,y
)
print("-"*100)
print(
   dict(zip(x,y))#teker teker x ve y degerlerini veriyor parantez içinde zip bu işe yariyor
)
plt.plot(x,y,
         color="r",
         linestyle="-.",
         marker="o",
         markerfacecolor="r",
         markeredgecolor="b",
         markersize=3,
         markeredgewidth=1,
         label="x^2+2x-10 Grafiği"
         )
plt.legend(loc=1)
plt.title("Çizgi Grafik")
plt.grid()
plt.xlabel("sayılar")
plt.ylabel("x^2+2x-10 sonuçu")
plt.show()
plt.close("all")#grafiğin bütün ayarlarını resetliyor