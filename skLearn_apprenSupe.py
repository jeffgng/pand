import sklearn
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

np.random.seed(0)
m=100 
X=np.linspace(0,10,m).reshape(m,1)
y=X + np.random.randn(m,1)

print(plt.scatter(X,y))

model=LinearRegression()
model.fit(X,y)
print("Score du modèle:" ,model.score(X,y))
print("Predictions:")
#print(model.predict(X))
print(plt.scatter(X,y))

plt.plot(X, model.predict(X), color='red')
plt.show()