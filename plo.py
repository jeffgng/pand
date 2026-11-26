import numpy as np
import matplotlib.pyplot as plt

x= np.linspace(0,2,10)
y= np.linspace(0,2,10)
plt.figure()
plt.plot(x,y, label='quadratique')
plt.plot(x,x**3, label='cubique')
plt.xlabel('axe x')
plt.ylabel('axe y')
plt.title('courbe')
plt.legend()
##plt.scatter(x, y)
plt.show()
plt.savefig('graph.png')