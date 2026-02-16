import pandas as pd
import numpy as np
import matplotlib.pyplot as mplt
import seaborn as nsn

df =pd.read_csv('csv_files/csv/cars.csv')

print(df.body_type.sample(50).sort_index())
