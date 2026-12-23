import matplotlib.pyplot as plt
import numpy as np

# Pie Chart : Circular chart divided into slices to show percentages of the total. For visualizing distribution among categories.
# Good for visualizing distributions among categories.

categories= ["Freshman","Sophomores","Juniors","Seniors"]
values = np.array([300,275,250,225])
colors = ["red","blue","green","yellow"]

plt.pie(values,
        labels=categories,
        autopct="%1.1f%%",
        colors=colors,
        explode=[0.2,0,0,0],
        shadow=True,
        startangle=180) 

plt.title("My College")
plt.show()