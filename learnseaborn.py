import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sn


data=sn.displot(titanic3['fare'])
print(data)
sn.jointplot('age', 'fare', data=titanic3, kind='hex')