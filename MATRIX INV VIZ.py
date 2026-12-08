import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

fig,ax = plt.subplots()

A = np.array([[1,2],[3,4]])
 
e1 = np.array([1,0])

e2 = np.array([0,1])

square = np.array([[0,0],[1,0],[1,1],[0,1],[0,0]])

def mat_inv():
  if np.linalg.matrix_rank(A) == 2:
   result = np.linalg.inv(A)
   return result
  else:
    print('given matrix is non-invertible')
    return None
  
def arrow(vec):
  ax.quiver(0,0,vec[0],vec[1],alpha="0.7")
  ax.text(vec[0]+.1,vec[1]+.1,str(vec))

def mat_mul(mat,other):
  if mat.shape[1] == other.shape[0]:
    return mat@other
  elif  mat.shape[1] == other.shape[1]:
    return (mat@other.T).T
  elif  mat.shape[0] == other.shape[1]:
    return (mat.T@other).T
  elif  mat.shape[0] == other.shape[0]:
    return (mat.T@other).T
  else:
    print("can't multiply check the shapes and try again!")

lisd = []

def plotting(frame):
  ax.clear()
  
  fig,ax = plt.subplots()

  if frame == 0: 
   #sq area before
   sq, = ax.plot(square[:,0],square[:,1],color="black",alpha=".2")

   #vectors bf tr
   vece1, = arrow(e1)
   vece2, = arrow(e2)

   lisd.append(sq,vece1,vece2)

  elif frame == 1:
   #sq area after tr
   transf = mat_mul(A,square)
   sqat, = ax.plot(transf[:,0],transf[:,1],color="blue",alpha=".4")
  
   #vectors af tr
   vece1tr, = arrow(mat_mul(A,e1))
   vece2tr, = arrow(mat_mul(A,e2))

   lisd.append(sqat,vece1tr,vece2tr)

  else:
   #sq area after tr is undone
   transf_un = mat_mul(transf,mat_inv())
   sqat_un, = ax.plot(transf_un[:,0],transf_un[:,1],color="blue",alpha=".4")
  
   #vectors af tr is undone
   vece1tr_un, = arrow(mat_mul(vece1tr,mat_inv()))
   vece2tr_un, = arrow(mat_mul(vece2tr,mat_inv()))

   lisd.append(sqat_un,vece1tr_un,vece2tr_un)

  fig.canvas.draw_idle()

updating = FuncAnimation(
                         fig,
                         plotting,
                         frames= 3
                             )


plt.show()


  
  