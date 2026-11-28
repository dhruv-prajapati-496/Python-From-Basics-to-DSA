import pandas as pd

# Let's create a database using our csv file

df = pd.read_csv("C:/Coding/Python Learning Journey/Pandas/read_csv.csv")
# Now we have a database to learn selection

# Selection By Column
print(df["name"]) # Whenever you print these types of dataframes, by default python will print first five and last five elements. 
# To print the complete data, you should use to_string() function. -> print(df["name"].to_string())

# To print Multiple columns
print(df[["name","student_id","branch","semester","result"]]) # It'll give you data in that the order of the command.
# Again, for the complete data, use to_string() function. -> print(df[["name","student_id","branch","semester","result"]].to_string())

# Selection By Rows
print(df.loc[0]) # You can access the rows by their index or lable.
# Suppose you don't remember the lables then while creating the dataframe, you can use index_col= argument to set a column as an index. and then you can access it like a lable.
df1 = pd.read_csv("C:/Coding/Python Learning Journey/Pandas/read_csv.csv",index_col= "name")
# Now let's select the row by the name. 
print(df1.loc["Arjun Jain"]) # This is how you can use names as index in pandas.

# Select only necessary columns in a row
print(df1.loc["Rahul Patel",["semester","result"]])

# You can also access a range of rows as well. Using slicing we can do that.
print(df1.loc["Rahul Patel" : "Kavya Mishra",["semester","result"]])

# You can use index_location (iloc()) function to access first 10 or any range of rows
print(df1.iloc[0:11])
# If you need every second row, then add step to the slicing
print(df1.iloc[13:25:2])
# Using indexes, you can also slice the columns so that you can access the particular columns
print(df1.iloc[13:25:2,0:4])



 

