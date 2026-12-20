import numpy as np

P = np.identity(2)
P = P[[1,0]]

shape = np.array([[0,0],[2,0],[2,1],[0,1],[0,0]])

import matplotlib.pyplot as plt

fig,ax = plt.subplots()

ax.plot(shape[:,0],shape[:,1])
ax.fill(shape[:,0],shape[:,1],color="skyblue",edgecolor='black',alpha=.6,label="before")
ax.quiver(0, 0, P[0, 0], P[1, 0], angles="xy", scale_units="xy", scale=1, color="green", label="P @ e1 (was x-axis)")
ax.quiver(0, 0, P[0, 1], P[1, 1], angles="xy", scale_units="xy", scale=1, color="orange", label="P @ e2 (was y-axis)")

transformed = shape @ P.T

ax.plot(transformed[:,0],transformed[:,1])
ax.fill(transformed[:,0],transformed[:,1],color="red",edgecolor='black',alpha=.6,label="after")

ax.set_axisbelow(True)
ax.set_xlim(-4,4)
ax.set_ylim(-4,4)

plt.grid(True)
plt.legend()

plt.show()