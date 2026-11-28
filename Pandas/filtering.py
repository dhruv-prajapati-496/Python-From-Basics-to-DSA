import pandas as pd

# Filtering : Keeping the rows that match a condition
df = pd.read_csv("C:/Coding/Python Learning Journey/Pandas/read_csv.csv",index_col= "name")

# Suppose, I need to filter the students who have result = pass
passed_student = df[df["result"] == "Pass"]
print(passed_student)

# For good percentage : Those who have scored more than 80% of marks
good_percentage = df[df["percentage"] >= 85]
print(good_percentage)

# We can also use c-type or ( | ) and c-type and ( & ) to filter.
# Just say i need those student who failed but have percentage more than 60
failedButHavePercentageMoreThan60 = df[(df["result"] == "Fail") & 
                                       (df["percentage"] >= 60)]
print(failedButHavePercentageMoreThan60)

