import pandas as pd

df=pd.DataFrame({
    "Name": ["john cena", "alice grey", "john son", "mike king"],
    "join_Date": ["2026-01-15", "2026-03-20", "2026-07-10", "2026-08-14"]
   
})

print(df.dtypes)

df["join_Date"]= pd.to_datetime(df["join_Date"])
df["year"]= df["join_Date"].dt.year
df["month"]= df["join_Date"].dt.month
df["day"]= df["join_Date"].dt.day
df["day_name"]= df["join_Date"].dt.day_name()
df["month_name"]= df["join_Date"].dt.month_name()
today= pd.to_datetime("2026-08-14")
df["days_since_joining"] = today - df["join_Date"]

print(df["month_name"].value_counts())