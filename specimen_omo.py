# import numpy as np
# import matplotlib.pyplot as plt

# ax = plt.axes(projection="3d")

# u = np.array([1,2,3])

# v = 5*u

# w = (3*u + v)*(-1)



# # v = np.array([2,3,1])

# # w = np.array([2,3,4])

# C = np.column_stack((u,v,w))


# def vec(v,t):
#  p = ax.quiver(0,0,0,v[0],v[1],v[2])
#  ax.text(v[0],v[1],v[2],t)
 
# vec(u,"u")
# vec(v,"v")
# vec(w,"w")

# ax.set_xlim(0.8,5.2)
# ax.set_ylim(1.8,10.2)
# ax.set_zlim(2.8,15.2)

# plt.show()


#calculus

# import numpy as np
# import matplotlib.pyplot as plt


# def y2(x):
#     return 

# #   y2 = ((x2-x1)+y1)
# #   plt.plot([x1,y1],[x2,y2])

# y2_ = y2(2,3,4)


# plt.show()

import numpy as np
import matplotlib.pyplot as plt

a = np.array([1,2])
b = np.array([1,7])

#magnitude

# a_m  = np.linalg.norm(a)
# b_m = np.linalg.norm(b)

#vec

# v = np.array([a_m,b_m])

# v_m = np.linalg.norm(v)

r = a+b

# def vec(*args,col,linestyle):
#   for v in args: 
#    veci = plt.plot([0,v[0]],[0,v[1]],color=col,linestyle=linestyle)
  

# vec(a,b,col="blue",linestyle="--")

# plt.plot([a[0],b[0]],[a[1],b[1]],color="red")

# plt.plot([0,r[0]],[0,r[1]],color="black")

# plt.show()