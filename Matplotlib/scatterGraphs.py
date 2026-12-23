import matplotlib.pyplot as plt
import numpy as np

# Scatter Graph = Shows the relationship between two variables. 
# Scatters helps us identify a correlation(+,-, None)
# Example: Study hours vs. Test Scores

x = np.array([0,1,1,2,3,4,5,6,7,7,8])  # Hours Studied
y= np.array([55,60,65,62,68,70,75,78,82,85,87]) # Grades

x1 = np.array([0,1,1,5,2,4,6,7,8,8])  # Hours Studied
y1= np.array([60,62,63,80,95,86,85,92,79,80]) # Grades

plt.scatter(x,y,color="blue",
            alpha=0.5,
            s = 200,
            label="Class A")

plt.scatter(x1,y1,color="red",
            alpha=0.5,
            s = 200,
            label="Class B")

plt.xlabel("Hours Studied")
plt.ylabel("Grades")
plt.title("Data of Students")
plt.legend()
plt.show()