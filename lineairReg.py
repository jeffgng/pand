from sklearn.linear_model import LinearRegression
from sklearn.neighbors import KNeighborsClassifier
import matplotlib .pyplot as plt
import numpy as np
import pandas as pd
model= LinearRegression()
model.fit(X,y)
model.score(X,y)
model.predict(X)
plt.plot(X, predictions, c='r')
y= titanic['survived']
x= titanic.drop('survived', axis=1)