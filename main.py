import pandas as pd

data = pd.read_csv("food_info.csv")

col = data.columns.to_list()
gram_columns = []
for i in col:
    if i.endswith("(g)"):
        gram_columns.append(i)
print()
