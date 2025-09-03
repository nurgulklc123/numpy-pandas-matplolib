#bu örnekte birim fiyat ve satış adetlerini grafiklere yerleştirin daha sonra toplam ciroyu üretin onuda grafiğe yerleştirin
import numpy as np
import matplotlib.pyplot as plt
satis_miktarlari=np.array([10,15,13,12,21,19])
birim_fiyat=np.array([1255.,1279.,1301,1308,1280,1345])
aylar=(["ocak","subat","mart","nisan","mayıs","haziran"])
plt.subplot(2,1,1)
plt.plot(aylar,satis_miktarlari,"b-.",label="satis miktarlari")
plt.legend(loc="best")
plt.title("satis miktarlari")
plt.subplot(2,1,2)
plt.plot(aylar,birim_fiyat,"r-",label="birim fiyat(TL/adet)")
plt.legend(loc="best")
plt.title("birim fiyat(TL/adet)")
plt.subplot(1,2,2)
plt.plot(aylar,birim_fiyat*satis_miktarlari,"g--",label="ciro(tl)")
plt.legend(loc="best")
plt.title("ciro(TL)")


plt.show()

