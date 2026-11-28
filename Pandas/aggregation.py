import pandas as pd

# Aggeregate functions : Reduces a set of values into a single summary value used to summarize and analyze data, often used by the groupby() function

df = pd.read_csv("C:/Coding/Python Learning Journey/Pandas/read_csv.csv",index_col="name")

# Let's find the mean of all numeric values.
# print(df.mean()) it'll give an error cause you can only find mean for numeric values, so you have to use numeric_only() function
print(df.mean(numeric_only=True))

# Let's sum all the numeric columns
print(df.sum(numeric_only=True))

# For minimum value
print(df.min(numeric_only=True))

# For maximum value
print(df.max(numeric_only=True))

# For count value
print(df.count())

# Those all above aggeregate functions apply to the whole dataframe

# Single column aggeregate functions
print(df["percentage"].mean()) # This is how we can apply aggeregate functions to the single column

# Using groupby() function : We can arrange our dataframes into different groups.
group = df.groupby("result")
print(group["percentage"].mean())



