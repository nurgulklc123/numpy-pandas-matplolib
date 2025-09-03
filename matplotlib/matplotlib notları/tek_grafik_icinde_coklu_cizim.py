import numpy as np
import matplotlib.pyplot as plt
"""
plt.close("all")
x=np.linspace(-10,+10,200)
plt.plot(x,np.sin(x),color="red",linestyle="-",marker="x",label="sin(x)")
plt.plot(x,np.cos(x),color="blue",linestyle="-.",marker="o",label="cos(x)")
plt.xticks(list(range(-10,10,1)))#x eksenini birer adımla yazdırdım
plt.title("sin(x) ve cos(x) grafikleri")

plt.legend(loc="best")
plt.show()
"""
#üsteki sana zor gelsiyse kolayca aşağidaki gibide yapılabilir
x=np.linspace(-5,+5,20)
plt.plot(x,np.sin(x),"r-",label="sin(x)")
plt.plot(x,np.cos(x),"b.",label="cos(x)")
plt.plot(x,1/np.sin(x),"k-,",label="1/sin(x)")
plt.legend(loc="best")
plt.show()


























