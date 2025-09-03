import numpy as np
import matplotlib.pyplot as plt
x = np.linspace(-np.pi, np.pi, 200)
y=x-(x**2)*np.sin(x)
plt.plot(x,y)
"""plt.xlim([-2,2]) #x te -2 ile +2 arasını işaretledi
plt.ylim([-1,1])#y de -1 ile1 arasını işaretledi"""
#belli bir noktaya tik koymak istiyorsak aşağıdaki işlemi yapıcaz
plt.xlim([-5,5])# kesit aldık
plt.xticks([-3,0,1])# aldıgımız kesitteki noktaları gösterdik
plt.yticks([-1,0,4,5])
#bu xticks yöntemi aralık belirlemedede kullanılıyor mesela grafiğin x degerlerini birer birer artsın istiyorsan ona göre yapıyorsun



plt.show()
