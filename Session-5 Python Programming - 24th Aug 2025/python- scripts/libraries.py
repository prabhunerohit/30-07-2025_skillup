import numpy as np
arr = np.array([1, 2, 3, 4, 5]) 
print(arr)

import pandas as pd
data = {'Name': ['Tom', 'Jerry', 'Mickey', 'Minnie'], 'Age': [10, 20, 30, 40]}
df = pd.DataFrame(data)
print(df)

import matplotlib.pyplot as plt
x = [1, 2, 3, 4, 5]
y = [10, 20, 25, 30, 35]
plt.plot(x, y) 
plt.show()
