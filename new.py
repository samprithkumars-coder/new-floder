import pandas as pd
df = pd.DataFrame({'data': ['10/2/2001', '11/2/2011','12/2/2011','13/2/2011'],
                    'Event': ['music','poetry','theatre','comedy'],
                    'Cost': [10000, 5000, 15000, 2000]})
# print(df)
df['discount_price'] = df.apply(lambda row: row.Cost * 0.9, axis = 1)
print(df)