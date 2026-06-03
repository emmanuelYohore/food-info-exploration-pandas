import pandas as pd

data = pd.read_csv("food_info.csv")

protein = data["Protein_(g)"] * 2
fat = data["Lipid_Tot_(g)"] * (-0.75)
rating = protein + fat

print(rating)

