import pandas as pd
import numpy as np
import openpyxl
import lxml
veriler=pd.read_xml(r"/Users/nurgulkilic/Downloads/veriler.xml")
df=pd.DataFrame(veriler)
print(df)
#df.rename(columns={"ulke":"Ülke"})#rename le satır ve sutunları degiştirebiliriz
flt=(df["ulke"]=="ABD")#ülkesi abd olanları ver
print(df.loc[flt,["ulke","tutar"]])#abd olanların ulke ve tutarları verdi

#dataframi başka bir kaynaga yazcajsanız aşağıdaki yapı kullanılır
#df.to_excel ile excele yazdiriyoruz to yazdıktan sonra istedginiz yere yazdirabilirsiniz

