# import numpy as np
# import pandas as pd
# import matplotlib.pyplot as plt
# import matplotlib.cm as cm 
# credit_df = pd.read_csv("credit_dataset.csv", sep="\t")
# print(credit_df.head())

# credit_df.plot(x='Age', y='Credit_Limit', kind='scatter', marker='o')
# plt.show()


# credit_df['Debt'].plot(kind='hist')
# plt.show()
# credit_df['Age'].plot(kind='box')
# plt.show()


# import numpy as np
# import matplotlib.pyplot as plt

# np.random.seed(102)
# grades = np.concatenate(([50,52,53,55,56,60,61,62,65,67]*20,
#                         np.random.randint(0,101,300)))

# Q1, Q3 = np.percentile(grades, [25,75])
# IQR = Q3 - Q1

# outliers = grades[(grades < Q1-1.5*IQR) | (grades > Q3+1.5*IQR)]
# print(outliers)

# plt.boxplot(grades)
# plt.show()


import numpy as np

data = [1,2,2,2,3,1,1,15,2,2,2,3,1,1,2]

mean = np.mean(data)
std = np.std(data)

outlier = []
for i in data:
    if abs((i - mean) / std) > 3:
        outlier.append(i)

print("Outliers:", outlier)