import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from mpl_toolkits.mplot3d import Axes3D
import seaborn as sns

iris=load_iris()
x=iris.data
y=iris.target
names= list(iris.target_names)

print(f'x contient {x.shape[0]} exemples et {x.shape[1]} variables')
print(f' il y a {np.unique(y).size} classes')
plt.scatter(x[:,0], x[:,1], c=y, alpha=0.5, s=x[:,2]*100)
plt.xlabel('longeur sepal')
plt.ylabel('largeur sepal')  



ax=plt.axes(projection='3d')
ax.scatter(x[:,0], x[:,1],x[:,2], c=y)
plt.show()

sns.pairplot(iris)
plt.show()