import pandas as pd

data = {
    "Name" : [" manaim", "basit", "mahnoor", "abdullah", "abdullah"],
    "Age" : [ 18, 20, 17, 18 , 19],
    "City" : ["   karachi", "/ lahore", "karachi", "    lahore", "   islamabad"],
    "Marks": [75, 90, 80, 85, 90]
}

df = pd.DataFrame(data)



df["City"]= df["City"].str.replace("/", "").str.strip()
print(df["City"])