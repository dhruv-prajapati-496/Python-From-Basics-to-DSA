import matplotlib.pyplot as plt
import numpy as np

# Bar Charts: compare categories of data by representing each category with a bar

categories = np.array(["Grains", "Fruits", "Vegetables", "Protein","Dairy","Sweets"])
values = np.array([4,3,2,5,3,1])
# Use plt.barh() function for the horizontal bar chart.
plt.bar(categories,values,
        color="skyblue")
plt.title("Daily Consumption")
plt.xlabel("Food")
plt.ylabel("Quantity")
plt.show()