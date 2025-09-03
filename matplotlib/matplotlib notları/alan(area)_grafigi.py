import matplotlib.pyplot as plt
import numpy as np
import random
x=range(1,15)
y=[1,4,6,8,4,5,3,2,4,1,5,6,8,7]
rassal_sayilar=[random.randint(15,30)for sayi in range(14)]
plt.fill_between(x,rassal_sayilar,color="orange")
plt.fill_between(x,y,color="green")
plt.plot(x,y,color="r")

plt.show()