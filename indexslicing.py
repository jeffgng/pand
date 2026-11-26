import numpy as np
import matplotlib.pyplot as plt
face= misc.face(gray=True)
plt.imshow(face,cmap=plt.cm.gray)
plt.show()
face.shape