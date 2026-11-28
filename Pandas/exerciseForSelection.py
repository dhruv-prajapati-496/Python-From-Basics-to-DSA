import pandas as pd
import string
# In this exercise, you've to ask user to enter a name, if the name exists in the database, then execute it's properties. 


df = pd.read_csv("C:/Coding/Python Learning Journey/Pandas/read_csv.csv",index_col= "name")

name = input("Enter Your Name: ")
name = string.capwords(name)
try:
    print(df.loc[name])
except KeyError:
    print(f"{name} not found.")