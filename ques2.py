import pandas as p
df = p.read_csv(r"C:\Users\Harshit Rana\Downloads\Mall_Customers.csv")
print(df.head(5))

rel = df[['CustomerID','Gender','Annual Income (k$)','Spending Score (1-100)']]
print(rel.head(5))

score_threshold = 50
low_score = df[df['Spending Score (1-100)']<score_threshold]
print(low_score.head(5))

high_spender = 80
high = df[df['Spending Score (1-100)']>high_spender]
print(high.head(5))



