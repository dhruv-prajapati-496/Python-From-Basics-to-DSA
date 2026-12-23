import matplotlib.pyplot as plt
import numpy as np

# Histograms: A visual representation of the distribution of quantitative data.
# They group values into bins(intervals)
# and counts how many falls in each range.

scores = np.random.normal(loc=75,scale=25,size=100)
scores = np.clip(scores, 0, 100)
plt.hist(scores, bins=30,
         color="lightgreen",
         edgecolor="black")
plt.title("Exam Scores")
plt.xlabel("Marks")
plt.ylabel("Student Count")

plt.show()