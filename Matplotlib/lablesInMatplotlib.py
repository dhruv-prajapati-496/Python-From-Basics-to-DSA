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
            ,linestyle= "solid"
            ,linewidth=2
            ,color= "#1c5bfc")

plt.title("Class Size",
          fontsize=20,
          family="Arial",
          fontweight="bold",
          color="Black")             # Title is used to add Title of the plot. 

# By default in this graph, the numbers of x axis are increasing by 0.5, we can force it to use only the given values.
plt.xticks(x)

# We can also change parameters of plot axis.

plt.tick_params(axis="both",
                colors="Green")

# X lable and Y lable are used to add lables to the axis. 

plt.xlabel("Year")
plt.ylabel("Students")
plt.plot(x,y1, **line_style)
plt.plot(x,y2, **line_style)        # Using ** we unpack the dictionary
plt.plot(x,y3, **line_style) 

plt.show()