import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv("data_out.csv")
print(df.shape)
print(df.info())
print(df.describe())
q1 = df.quantile(0.25)
q3 = df.quantile(0.75)
iqr = q3-q1
print(iqr)
print(df<(q1-1.5*iqr)) | (df> (q3 + 1.5 * iqr))