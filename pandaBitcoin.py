import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

bitcoin = pd.read_csv('BTC-EUR.csv', index_col='Date', parse_dates=True)
#print(bitcoin.shape)
#print(bitcoin.head())
#print(bitcoin['Close'].plot())
#print(bitcoin.index)
#bitcoin.loc['2019','Close'].resample('W').mean().plot()
#plt.show()*//


plt.figure(figdize=(12,6))
bitcoin.loc['2019', 'Close'].resample('M').mean().plot(Label='moyenne par mois', lw=3,ls=':', alpha=0.8)
bitcoin.loc['2019', 'Close'].resample('W').mean().plot(Label='moyenne par semaine', lw=2,ls='--', alpha=0.8)

plt.legend()
plt.show()