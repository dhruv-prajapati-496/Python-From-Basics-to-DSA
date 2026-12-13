# Here's a graph plot of different lines
import matplotlib.pyplot as plt

x = [2024,2025,2026,2027]
y1 = [30,35,37,29]
y2 = [15,80,5,23]
y3 = [150,180,50,10]
line_style = dict(marker="."
            ,markersize=30
            ,markerfacecolor="Green"
            ,markeredgecolor= "Black"
            ,linestyle= "dashed"
            ,linewidth=4
            ,color= "#1c5bfc")

plt.plot(x,y1, **line_style)
plt.plot(x,y2, **line_style)        # Using ** we unpack the dictionary
plt.plot(x,y3, **line_style) 

plt.show()