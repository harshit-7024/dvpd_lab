import pandas as p
df = p.read_csv(r"C:\Users\Harshit Rana\Downloads\Coffee_Chain_Sales -selected-columns.csv")
#1.Load the dataset and report the total number of rows (records/orders) and columns (features).

print("Total number of rows:", df.shape[0])
print("Total number of columns:", df.shape[1])

#2.List all column names and their data types. Identify numerical, categorical and date/time variables.

print("Column names and data types:")
print(df.dtypes)
numerical = df.select_dtypes(include=['int64', 'float64']).columns.tolist()
categorical = df.select_dtypes(include=['object', 'category']).columns.tolist()
datetime = df.select_dtypes(include=['datetime64[ns]', 'datetime64']).columns.tolist()
print("Numerical variables:", numerical)
print("Categorical variables:", categorical)
print("Date/Time variables:", datetime)

#3.Find the number of missing values in each column and describe how you would handle them, if present.
missing_values = df.isnull().sum()

print("Missing values in each column:")
print(missing_values)

#4.Check for duplicate rows and inconsistent entries. Remove or correct them where appropriate.
duplicate_count = df.duplicated().sum()

print("Number of duplicate rows:", duplicate_count)

duplicates = df[df.duplicated()]
print("\nDuplicate rows:")
print(duplicates)

df = df.drop_duplicates()
