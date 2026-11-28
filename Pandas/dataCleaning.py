import pandas as pd

# Data Cleaning : the process of fixing/removing: incorrect, incomplete or irrelevent data. 75% of work done with pandas is data cleaning.
df = pd.read_csv("C:/Coding/Python Learning Journey/Pandas/read_csv.csv",index_col="name")

# 1. Drop irrelevent columns
# df = df.drop(columns= "result") This will drop the column 

# 2. Handle missing data
# df = df.dropna(subset=["mathematics"]) removes those values who don't have any value in mathematics
# df = df.fillana({"mathematics" : "None"}) fills None in place of empty value in mathematics.

# 3. Fix inconsistent values
# df["mathematics"] = df["mathematics"].replace({100 : 99}) # Replaces all the 100's with 99 in mathematics column.

# We can pass more than one value. 
df["mathematics"] = df["mathematics"].replace({100 : 99,
                                              49.5 : 50})

# 4. Standadize text
# df["name"] = df["name"].str.lower() converts all the names into lowercase letters. 

# 5. Fix data types
# df["mathematics"] = df["mathematics"].astype(int) replaces floats with integers.

# 6. Remove duplicate values
# df = df.drop_duplicates() this will remove all the duplicate values. 