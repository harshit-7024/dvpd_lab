import pandas as p
df = p.read_csv(r"C:\Users\Harshit Rana\Downloads\Students_Performance.csv")
print(df.head(5))
print("\n")

print(df.tail(5))
print("\n")

print("rows:",df.shape[0])
print("\n")

print("column:",df.shape[1])
print("\n")

print("column name: ",list(df.columns))
print("\n")

print("data types:\n",df.dtypes)

print("\nMean:\n", df.mean(numeric_only=True))

print("\nmedian:\n",df.median(numeric_only = True))

print("\nmode:\n",df.mode(numeric_only = True))

print("\nStd deviation:\n",df.std(numeric_only = True))

print("Missing values per column:\n", df.isnull().sum())

print("Any duplicates?", df.duplicated().any())

print("Club_Join_Date:",df["Club_Join_Date"].unique)