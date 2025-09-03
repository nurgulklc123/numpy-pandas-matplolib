import  matplotlib.pyplot as plt
import numpy as np

x=np.linspace(-10*np.pi,10*np.pi,100)
y=np.sin(x)
print(y)
plt.plot(x,y)
plt.title("sinx grafiği")
plt.xlabel("Sayılar")
plt.ylabel("sin X")
plt.grid()#izgara grafiğe cizgiler koymak



plt.show()
