import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("Credit_Card.csv")

df.plot("Credit_Limit", "Avg_Purchase", kind="scatter")
plt.show()
