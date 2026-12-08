import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation 

A = np.array([[1,2],[4,5]])

e1 = np.array([1,0])

e2 = np.array([0,1])

square = np.array([[0,0],[1,0],[1,1],[0,1],[0,0]])


#identity matrix of same shape as mat A
def identity(Ai):
 I = np.zeros(Ai.flatten().shape)
 n = Ai.shape[0]
 indx = 0
 for i in range(n):
  I[indx] = 1
  indx += n + 1
 return I.reshape(n,n)


class Gauss_inv():
    lisd = []
    fig,ax = plt.subplot_mosaic([["left","right"]])
    # coln = 0
    rown = 0 
    def __init__(self,mat):
        self.A = mat
        self.I = identity(mat)
    

    #indice of row/coln for lower/upper el of mat
    def i(self,rown,j):
          self.zi(j,rown)

        #  self.coln += 1
        #  self.j(self.coln)


    #indice of coln/row for upper/lower el of mat
    # def j(self,coln=0):
    #   self.i(coln)
     
    #multipling factor for row opn
    def zi(self,j,i):
       zl = -self.A[i][j]/self.A[i+1][j]
       zu = -self.A[j][i]/self.A[j+1][i]
       self.up_mtx(zl,i,j)
       self.up_mtx(zu,i,j)
     
    #row operation 
    def up_mtx(self,z,i,j):
       self.A[i] = z*self.A[i+1] + self.A[i]
       self.I[i] = z*self.I[i+1] + self.I[i]

       if j == 0:
        self.plotting(0)
        self.plotting(1)
        self.plotting(2)
       else:
        self.plotting(2)

       if i != self.A.shape[0]-2:
        i += 1
        self.i(i,j)
     
    def arrow(self,vec):
      Gauss_inv.ax.quiver(0,0,vec[0],vec[1],alpha=0.7)
      Gauss_inv.ax.text(vec[0]+.1,vec[1]+.1,str(vec))

    def mat_mul(self,mat,other):
       if    mat.shape[1] == other.shape[0]:
        return mat@other
       elif  mat.shape[1] == other.shape[1]:
        return (mat@other.T).T
       elif  mat.shape[0] == other.shape[1]:
        return (mat.T@other).T
       elif  mat.shape[0] == other.shape[0]:
        return (mat.T@other).T
       else:
        print("can't multiply check the shapes and try again!")

    def plotting(self,frame): 

      for ax in Gauss_inv.ax.values():
       ax.clear()
       ax.set_xlim(-1,7)
       ax.set_ylim(-1,7)
       ax.set_aspect('equal', 'box')
       ax.grid(True, linestyle='--', alpha=0.3)

      if frame == 0:
       
       for ax in Gauss_inv.ax.values():
         ax.set_title('Stage 1: Original square and basis vectors')

      #sq area before
       sq, = Gauss_inv.ax.plot(square[:,0],square[:,1],color="black",alpha=.2)

       #vectors bf tr
       vece1 = self.arrow(e1)
       vece2 = self.arrow(e2)

       Gauss_inv.lisd.append(sq,vece1,vece2)

      elif frame == 1:
       
       for ax in Gauss_inv.ax.values(): 
         ax.set_title('Stage 2: After transformation by A')

      #sq area after tr
       transf_A = self.mat_mul(A,square)
       sqat_A, = Gauss_inv.ax["right"].plot(transf_A[:,0],transf_A[:,1],color="blue",alpha=.4,label='Transformed square')
       
       transf_I = self.mat_mul(identity(A),square)
       sqat_I, = Gauss_inv.ax["left"].plot(transf_I[:,0],transf_I[:,1],color="blue",alpha=.4,label='Transformed square')
       

      #vectors af tr (muly with A)
       vece1_at_A = self.arrow(self.mat_mul(A,e1))
       vece2_at_A = self.arrow(self.mat_mul(A,e2))

       vece1_at_I = self.arrow(self.mat_mul(identity(A),e1))
       vece2_at_I = self.arrow(self.mat_mul(identity(A),e2))

       Gauss_inv.lisd.append(sqat_A,sqat_I,vece1_at_A,vece2_at_A,vece1_at_I,vece2_at_I)

      else:
              
       for ax in Gauss_inv.ax.values(): 
         ax.set_title('Stage 3: After row operation')

       #sq area after row oprtn
       transf_As = self.mat_mul(self.A,square)
       transf_ropn_A = self.mat_mul(transf_As,self.A)
       sqat_ropn_A, = Gauss_inv.ax["right"].plot(transf_ropn_A[:,0],transf_ropn_A[:,1],color="blue",alpha= .4,label='Row-op result')
       
       transf_Is = self.mat_mul(self.I,square)
       transf_ropn_I = self.mat_mul(transf_Is,self.I)
       sqat_ropn_I, = Gauss_inv.ax["right"].plot(transf_ropn_I[:,0],transf_ropn_I[:,1],color="blue",alpha= .4,label='Row-op result')
       

       #vectors af ropn
       vece1_aropn_A = self.arrow(self.mat_mul(self.mat_mul(self.A,e1),self.A))
       vece2_aropn_A = self.arrow(self.mat_mul(self.mat_mul(self.A,e2),self.A))

       vece1_aropn_I = self.arrow(self.mat_mul(self.mat_mul(self.A,e1),self.A))
       vece2_aropn_I = self.arrow(self.mat_mul(self.mat_mul(self.A,e2),self.A))

       Gauss_inv.lisd.append(sqat_ropn_A,sqat_ropn_I,vece1_aropn_A,vece2_aropn_A,vece1_aropn_I,vece2_aropn_I)

      Gauss_inv.ax.legend(loc='upper left')
      Gauss_inv.fig.canvas.draw_idle()
    
# m = A.shape[0]

# fms = np.square(m) - m 

obj = Gauss_inv(A)

updating = FuncAnimation(
                         obj.fig,
                         obj.i,
                         frames= (obj.A.shape[1]-2) + 1,
                         fargs= (obj.rown,),
                         interval=1000,
                         repeat=False
                             )

plt.show()


  
  