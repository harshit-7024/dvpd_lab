import pandas as p
import matplotlib.pyplot as plt

df = p.read_csv(r"C:\Users\Harshit Rana\Downloads\StudentsPerformance.csv")

print(df.head(5))           #Q1

selected = df[['gender','math score','reading score','writing score']]
print(selected.head(5))             #Q2

fail_score = 45
fail = df[df['math score']<fail_score]
print(fail.head(5))                 #Q3

# gender ditribution in fail students #Q4
male_fail = df[(df['gender']=='male') & (df['math score']<fail_score)]
male_count = len(male_fail)
print(f"{male_count} male students failed")               

female_fail = df[(df['gender']=='female') & (df['math score']<fail_score)]
female_count = len(female_fail)
print(f"{female_count} female students failed")           

#Q5 Plot the Math score distribution as a bar/histogram chart.
# bar
math_scores = df['math score']
df['math score'].value_counts().sort_index().plot(kind='bar',figsize=(12,5))
plt.title("math score distribution")
plt.xlabel("Math score")
plt.ylabel("Number of students")
plt.show()

# histogram
df['math score'].plot(kind = 'hist',figsize = (12,5),bins = 20,edgecolor = 'black')
plt.title("math score distribution")
plt.xlabel("Math score")
plt.ylabel("Number of students")
plt.show()