import numpy as np
import matplotlib.pyplot as plt
plt.close("all")
x=np.linspace(-10,10,200)
plt.subplot(2,1,1, facecolor="b")#2 satır b1 sutuna bölünecek cizdigin grafik 1. grafik , satır sutunu carpmarsan kaç grafik için yer bölecegini gösteriri
#birinci grafik
plt.plot(x,np.sin(x),color="r",label="sin(x) cizgisi")
plt.legend(loc="best")
plt.title("sin(x) grafigi")
plt.subplot(2,1,2, facecolor="g")
#ikinci grafik
plt.plot(x,np.cos(x),color="b",label="cos(x) cizgi")
plt.legend(loc="best")
plt.title("cos(x) grafigi")




plt.show()
