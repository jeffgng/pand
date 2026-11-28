import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

iris= pd.read_csv('iris.csv')
#print(iris.shape)
print(iris.head())
#plt.scatter(iris['sepal_length'], iris['sepal_width'])
sns.pairplot(iris,) #hue='variety')
titanic= sns.load_dataset('titanic')
titanic.head() 
sns.catplot(x='pclass', y='age', data=titanic, hue='sex')
sns.boxplolt(x='pclass', y='age', data=titanic, hue='sex')
plt.show()