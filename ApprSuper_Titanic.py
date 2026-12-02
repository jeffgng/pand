import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
import sklearn
from sklearn.linear_model import LinearRegression
from sklearn.neighbors import KNeighborsClassifier

#titanic= pd.read_excel('titanic.xls')
titanic = sns.load_dataset('titanic')
titanic= titanic[['survived', 'pclass', 'sex','age']]
titanic.dropna(axis=0, inplace=True)
titanic['sex'] = titanic['sex'].map({
    'male': 0,
    'female': 1
})
print(titanic.head())


model= KNeighborsClassifier()
y= titanic['survived']
X=titanic.drop('survived', axis=1)
model.fit(X,y)
print(model.score(X,y))
def survie(model, pclass=3, sex=0, age=30):
    x= np.array([pclass, sex, age]).reshape(1,3)
    print(model.predict(X))
    print(model.predict_proba(X))
survie(model)