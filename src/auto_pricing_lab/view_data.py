from auto_pricing_lab.load_data import load

df1 = load("freq")
print(df1.head())

df2 = load("sev")
print(df2.head())