import pandas as pd 

df = pd.DataFrame({
      "Names": ["john","eva"],
      "january": [87,90],
      "august": [40,80],
      "october": [90,90]
})

print(df.melt(id_vars="Names", var_name="Month", value_name="Marks"))