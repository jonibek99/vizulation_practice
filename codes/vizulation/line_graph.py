import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df=pd.read_csv('csv_files/csv/cars.csv')
plt.figure(figsize=(12,8))
plt.xlabel('mileage')
plt.ylabel('price')
sns.lineplot(data=df)
plt.savefig('pictures/line_graphs/line_graph.svg')
plt.show()
