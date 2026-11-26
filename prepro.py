import numpy as np
from sklearn.preprocessing import LabelEncoder

X= np.array(['chat', 'chien', 'chat', 'oiseau'])
transformer=LabelEncoder()
transformer.fit_transform(X)
