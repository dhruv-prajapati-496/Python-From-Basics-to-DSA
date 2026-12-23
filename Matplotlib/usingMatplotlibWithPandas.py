import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("Matplotlib/data.csv")

type_counts = df["branch"].value_counts()
colors = ["red","blue","purple","green","orange"]
plt.bar(type_counts.index, type_counts.values,
        edgecolor="black",
        color="#2bfbbf")
plt.xlabel("Branches")
plt.ylabel("Number of Students")
plt.tight_layout()
plt.title("Students Distribution by Branches")
plt.show()