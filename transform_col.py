import pandas as pd

data = pd.read_csv("food_info.csv")

sodium_grams = data["Sodium_(mg)"] / 1000
sugar_milligrams = data["Sugar_Tot_(g)"] * 1000
# print(sodium_grams)
# print(sugar_milligrams)

gp_per_gw = data["Protein_(g)"] / data["Water_(g)"]

cal_and_iron = data["Calcium_(mg)"] + data["Iron_(mg)"]

print(gp_per_gw)
print(cal_and_iron)