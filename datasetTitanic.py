import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_excel('titanic.xls', engine='calamine')
print(df.shape)
print(df.head())
df= df.drop(['sibsp','parch','ticket','fare','cabin','embarked','boat','body','home.dest'], axis=1)
print(df.head())
print(df.describe())
df= df.dropna(axis=0)
print(df.shape)
print(df['pclass'].value_counts().plot.bar())
print(df.groupby(['sex'], ['survived']).mean())
df= df.set_index('name')

print(df['age'])