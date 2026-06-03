import pandas as pd

data = pd.read_csv("food_info.csv")

prot_max = data["Protein_(g)"].max()
lip_max = data["Lipid_Tot_(g)"].max()
normalized_p = data["Protein_(g)"] / prot_max
normalized_f = data["Lipid_Tot_(g)"] / lip_max

data["Normalized_Protein"] = normalized_p
data["Normalized_Fat"] = normalized_f  

score_p = data["Normalized_Protein"] * 2
score_f = data["Normalized_Fat"] * -0.75 

score = score_p + score_f

data["Norm_Nutr_index"] = score
data.sort_values("Norm_Nutr_index",inplace=True, ascending=False)

print(data)

