# Here's a graph plot of different students in different years in a class.
import matplotlib.pyplot as plt

x = [2024,2025,2026,2027]
y = [30,35,37,29]

# We can use a keyword argument called marker to show the points. it can be a symbol like *,.,+,v,o etc.
# Marker size argument decides the size of the marker. 
# Marker color argument changes the color of the marker, you can use rgb values, hexadecimal values, color name or hsl values.
plt.plot(x,y,marker="."
            ,markersize=30                          # For markersize you can also use ms
            ,markerfacecolor="Green"                # For markerfacecolor you can also use mfc
            ,markeredgecolor= "Black"               # For markeredgecolor you can also use mec
            ,linestyle= "dashed"                    # linestyle changes the style of a line, by default it was straight line, but now it is dashed. we can also use dotted and dashdot. if we set it to None then there will be no line.
            ,linewidth=4                         # linewidth changes the width of a line.
            ,color= "#1c5bfc")                   # linecolor changes the color of a line.

plt.show()