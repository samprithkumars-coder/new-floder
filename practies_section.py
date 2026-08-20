# import pandas as pd
# import numpy as np
# import seaborn as sns


# df = pd.read_csv('titanic.csv.csv')


# print(df.head())



# import pandas as pd
# import numpy as np
# import seaborn as sns


# df = pd.read_csv('titanic.csv.csv')


# df.info()


# print(df.describe())




# import pandas as pd
# import numpy as np
# import seaborn as sns


# df = pd.read_csv('titanic.csv.csv')


# print(df.describe())


# print(df.duplicated().sum())





import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
df = pd.read_csv('titanic.csv.csv')
df.info()
print(df.describe())
print(df.duplicated().sum())
print(df['pclass'].unique())
print(df['survived'].unique())
print(df['gender'].unique())
print(pd.array([1, 2, 3], dtype=np.int64))
print(pd.array([0,1], dtype=np.int64))
print(pd.array(['male','female'], dtype=object))
sns.countplot(x=df['pclass'])
df.replace(np.nan,'0',inplace=True)
df.isnull().sum()
df[df['pclass']==1].head()
df[['fare']].boxplot()
sns.heatmap(df.corr(numeric_only=True),annot=True)
plt.show()





