import numpy as np
import matplotlib.pyplot as plt

#returns coeffs for ro-opns - i++ each time accessed
class mat_maintainer:
    def __init__(self,A):
        self.A = A
        self.shp = self.A.shape[0]
        self.n = np.zeros_like(self.shp)
        self.it = iter(self.idntty_cols())
    

    def  __call__(self):
        return np.linalg.solve(self.A,self.it)

    @classmethod
    def ret_mat(cls,self):
       return self.A
       

    def idntty_cols(self):
       ics = np.array([])
       for _ in range(self.shp):
            x = self.n
            x[_] = 1
            ics = np.append(ics,x)

class other_math:
    def __init__(self):
        pass
    super.__init__()

def mat_mul(mat,other):
  if mat.shape[1] == other.shape[0]:
    return np.matmul(mat,other) #mat@other
  elif  mat.shape[1] == other.shape[1]:
    return np.inner(other,mat)    #(mat@other.T).T
  elif  mat.shape[0] == other.shape[1]:
    return (mat.T@other).T
  elif  mat.shape[0] == other.shape[0]:
    return (mat.T@other).T
  else:
    print("can't multiply check the shapes and try again!")

class fig_asthetics:
     def __init__(self,fig=None,ax=None,obj=None):
            self.fig = fig
            self.ax = ax
            self.obj = obj
     super().__init__()

    #  @classmethod
    #  def classifier(cls,self,obj):
    #     type(obj)

       
     def plot_asp(self):
        for ax in self.ax.flat:
         
         ax.set_facecolor("white")    
         ax.set_title("Subspace / Linear System View", fontsize=12)
         ax.set_xlabel("x")
         ax.set_ylabel("y")
         ax.grid(True, linestyle="--", alpha=0.35)
         ax.axhline(0, color="black", linewidth=0.8, alpha=0.5)
         ax.axvline(0, color="black", linewidth=0.8, alpha=0.5)
         ax.set_aspect("equal", adjustable="box")

        self.fig.patch.set_facecolor("#f5f5f5")
        self.fig.subplots_adjust(left=0.08, right=0.68, bottom=0.12, top=0.90)
        
        self.plot(np.array([0.2, 0.2], dtype=float))

     def line_asp(self):
        from matplotlib.lines import Line2D
        from matplotlib.text import Text
        # from matplotlib.patches import Rectangle
        # from matplotlib.collections import PatchCollection
        from matplotlib.quiver import Quiver
        from mpl_toolkits.mplot3d.art3d import Poly3DCollection


        for ob in self.obj:

         if isinstance(ob,Line2D):
           ob.set_color()

         elif isinstance(ob,Text):
           ob.set_color()
           ob.set_size()

         elif isinstance(ob,Quiver):
           self.obj.set_color()


         elif isinstance(ob,Poly3DCollection):
           
           colors = [
                  'red',
                  'blue',
                  'green',
                  'yellow',
                  'orange',
                  'purple'
                   ]
           
           ob.set_alpha(0.2) 
           ob.set_facecolor(colors)
           #ob.set_edgecolor('black')

         # elif isinstance(ob,PatchCollection):
         #   ob.set_facecolor('')
         #   ob.set_edgecolor()
       
class plotting_mthds(other_math,fig_asthetics):
   def __init__(self):

      mat = mat_maintainer.ret_mat()

      proj = '3d' if mat.shape[1] >= 3 else None

      fig,ax = plt.sublpot(
          """
            A
            BC
            D
            """,
            subplot_kw={'projection':proj} 
          )
      
      self.ianv = ax["A"]
      self.enia = ax["B"]
      self.anv  = ax["C"]
      self.env  = ax["D"]
      self.v    = np.array([0,0],
                           [1,0],
                           [1,1],
                           [0,1],
                           [0,0]
                           )
      self.v_3d = np.asarray([
                  (0, 0, 0),
                  (1, 0, 0),
                  (1, 1, 0),
                  (0, 1, 0),
                  (0, 0, 1),
                  (1, 0, 1),
                  (1, 1, 1),
                  (0, 1, 1)
                         ])
      
      fig_asthetics.__init__(fig,ax)

      super().__init__()
    
   def shape(self,ax,mat,other):
          tr_vec = self.mat_mul(mat,other)
          if tr_vec.shape[1] == 2:
           line, = ax.plot(tr_vec[:,0],tr_vec[0,:])
          else:
           line, = ax.plot(tr_vec[:,0],tr_vec[0,:],)
          fig_asthetics.__init__(obj=line)

   def cube(self,  
             a,
             #vertices
             v = np.asarray([
                  (0, 0, 0),
                  (1, 0, 0),
                  (1, 1, 0),
                  (0, 1, 0),
                  (0, 0, 1),
                  (1, 0, 1),
                  (1, 1, 1),
                  (0, 1, 1)
                         ]),
             mat = None
                         ):
    if mat:
       v = mat_mul(v,mat)
       
   # Edges
    edges = [
    (0,1), (1,2), (2,3), (3,0),   # bottom
    (4,5), (5,6), (6,7), (7,4),   # top
    (0,4), (1,5), (2,6), (3,7)    # vertical
     ]

    for i, j in edges:
     x = [v[i][0], v[j][0]]
     y = [v[i][1], v[j][1]]
     z = [v[i][2], v[j][2]]

     a.plot(x, y, z)

    from mpl_toolkits.mplot3d.art3d import Poly3DCollection
    
    faces = [
         [v[0], v[1], v[2], v[3]],  # bottom
         [v[4], v[5], v[6], v[7]],  # top
         [v[0], v[1], v[5], v[4]],  # front
         [v[2], v[3], v[7], v[6]],  # back
         [v[0], v[3], v[7], v[4]],  # left
         [v[1], v[2], v[6], v[5]]   # right
         ]
     
    
    cube = Poly3DCollection(faces)#,facecolors=colors)
         
    a.add_collection3d(cube)

   def vec(self,shp,vec,a,zo):
           argss = []
   
           vecc = self.mat_mul(shp,vec)
           for i,sq in enumerate(vecc):
             argss = np.append(argss,[0,sq])
             vecs = a.quiver(argss[::2],argss[1::2],angles='xy',scale_units='xy',scale=1,zorder=zo)
             txt  = a.text(argss[1::2] + 0.23)
             fig_asthetics.__init__(obj=(vecs,txt))

class orchestra(plotting_mthds,fig_asthetics,other_math,mat_maintainer):
   def __init__(self):
      pass

   super.__init__()

   

   
           
   
   



