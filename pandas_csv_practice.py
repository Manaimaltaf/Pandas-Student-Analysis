import pandas as pd

df = pd.read_csv(r"C:\Users\DELL\OneDrive\Documents\students.csv")
df["Total"]= df["Math"] + df["English"] + df["Computer"]
df["Average"]= df["Total"]/ 3

print("Class Average:", df["Average"].mean())
print("Highest Total:", df["Total"].max())
print("Lowest Total:", df ["Total"].min() )
print("Students:", len(df))

df.to_csv("students_analyzed.csv", index=False)