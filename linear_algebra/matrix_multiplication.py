import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
#usual mat mult

# A 3x3
A = np.array([
              [2,3],
              [5,7],
              [9,0]
              ])

# # B 3x2
# B = np.array([
#               [4,5],
#               [14,7],
#               [9,8]
#               ])

e1 = np.array([[1],[0]])
e2 = np.array([[0],[1]])

class matmulmethod():
 fig,ax = plt.subplot_mosaic([["left"],["right"]])
 def __init__(self):
  pass

 # cij = sum(ain*bnj) where, n = 0->j and 0->i
 @staticmethod
 def cij(A,other):
  AB = np.array([])
  ni = 0
  nj = 0

  Ash = A.shape[1]
  Osh = other.shape[0]
  
  while ni < Osh and nj < Ash :
   
   sum = 0
   for i,j in zip(other[:,ni],A[nj,:]):
    sum += i*j
   AB = np.append(AB,sum)
  ABr = AB.reshape(Ash,Osh)
  return ABr

 #method - 1 

 # cij = sum(ain*bnj) where, n = 0->j and 0->i

 mat_mu_e1 = cij(A,e1)
 mat_mu_e2 = cij(A,e2)

 #method - 2

 #BLOCK METHOD

 # A1B1 + A2B2 where A1,A2 & B1,B2 are blocks of matrices A,B

#  mat_tr_2a = cij(A[:,0],B[0,:])

#  mat_tr_2b = cij(A[:,1],B[1,:])

#  mat_tr_2c = cij(A[:,2],B[2,:])

 #A square of unit area before transformation
square = np.array([[0,0],[1,0],[1,1],[0,1],[0,0]])

#method-2 matrix transformation
class transf():
 sum = np.zeros((5,3))

 def __init__(self,trans,vec):
   self.trans = list(trans)
   self.vec = list(vec)

 #method to append to the trans list
 def atrans(self,submat,vec):
  self.trans.append(submat)
  self.vec.append(vec)
  transf.sum += submat
 
 #
 def pass_atrans(self,i=(A.shape[0]//2)-1,j= (square.shape[1]//2)-1):
  if i == 0:
   for e in list(e1,e2):
    self.atrans(matmulmethod.cij(A[i],square.T[:,0:j]).T,matmulmethod.cij(A[i],e))
    self.pass_atrans(i=i+2,j=j+2)
  else:
   for e in list(e1,e2):
    self.atrans(matmulmethod.cij(A[i-1:i],square.T[:,j-1:j]).T,matmulmethod.cij(A[i],e))
    self.atrans(sum)
 
  

 def rt(self):
  return self.trans


#plotting
class plotting():

 figd,axd = plt.subplot_mosaic(
                               [["left","right"]],
                               subplot_kw = {
                                "left":{"projection":"3d"},
                                "right":{"projection":"3d"}
                                }
 )
 
 
 def arrow(ax,vec):
  ax.quiver(0,0,vec[0],vec[1])
  ax.text(vec[0],vec[1],str(vec))

 def tsq_n_f(ax,cu_trans):
   ax.plot(cu_trans[:,0],cu_trans[:,1],colour="blue")
   ax.fill(cu_trans[:,0],cu_trans[:,1],alpha=.7)

 def arrow_3d(ax,vec):
  ax.quiver(0,0,0,vec[0],vec[1],vec[2])
  ax.text(vec[0],vec[1],vec[2],str(vec))


 def tsq_n_f_3d(ax,cu_trans):
   ax.plot(cu_trans[:,0],cu_trans[:,1],cu_trans[:,2],colour="blue")
   ax.fill(cu_trans[:,0],cu_trans[:,1],cu_trans[:,2],alpha=.7)

 def plot(self,frame):


  #unit square before transformation - on both 
  for a in matmulmethod.ax.values():
   
   usq, = a.plot(square[:,0],square[:,1],color="black")
   usqf, = a.fill(square[:,0],square[:,1],alpha=.4)
   arr1, = self.arrow(a,e1)
   arr2, = self.arrow(a,e2)
  
  transdiag_l = []



  def transdiag(self):
   
   #unit square after transformation - method-1 - on left
   usqtb_n_f_1, = self.tsq_n_f_3d(self.axd["left"],matmulmethod.cij(A,square.T).T)
   tr_arrow_1, = self.arrow_3d(self.axd["left"],matmulmethod.cij(A,square.T).T)

   cu_trans = transf[frame]
  
   #unit square after transformation - method-2 - on right
   usqtb_n_f_2k, = self.tsq_n_f_3d(self.axd["right"],cu_trans)
   tr_arrow_2k, = self.arrow_3d(self.axd["right"],)

   if frame == 0:
    transdiag_l.append(usqtb_n_f_1,usqtb_n_f_2k,usq[0],usqf[0],arr1[0],arr2[0],tr_arrow_1)
   else:
    transdiag_l.append(usqtb_n_f_1,usqtb_n_f_2k,usq,usqf,arr1,arr2,tr_arrow_2k)

  return transdiag_l

  

  # if frame == 0:
  #  return usq[0],usqf[0],arr1[0],arr2[1],transdiag_l[0],usqt
  # if frame == 1:
  #  return usq[1],usqf[1],arr1[1],arr2[1],transdiag_l[1],usqt
  
  
 
updating = FuncAnimation(
                         plt.gcf(),
                         transf.plot,
                         frames= len(transf.trans)
)

plt.show()

