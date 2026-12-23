import matplotlib.pyplot as plt
import numpy as np

# Figure: The Entire Canvas
# AX: A single plot (subplot)

x = np.array([1,2,3,4,5])

figure ,axes = plt.subplots(2,2)

axes[0,0].plot(x,x*2,color="red")
axes[0,0].set_title("x*2")

axes[0,1].plot(x,x**2,color="blue")      # You don't need to use plot everytime, you can use bar in the place of plot here in this line.
axes[0,1].set_title("x**2")

axes[1,0].plot(x,-0.25*x,color="green")  # You don't need to use plot everytime, you can use pie in the place of plot here in this line.
axes[1,0].set_title("-0.25*x")

axes[1,1].plot(x,x**0.25,color="purple") # You don't need to use plot everytime, you can use hist in the place of plot here in this line.
axes[1,1].set_title("x**0.25")
plt.tight_layout()
plt.show()