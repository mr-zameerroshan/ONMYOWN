import numpy as np
import matplotlib.pyplot as plt

class lu_dec:
    fig,ax = plt.subplot_mosaic(
                                    """   
                                        AAB
                                        CCD
                                            """
                                               )
    def __init__(self,A):
       self.A = A
       self.Ai = A.flatten()
       self.len = self.Ai.shape[0]
       self.m = A.shape[0]
       self.basis_n_sqs_i = self.basis_n_sqs(self)
       
   #  def lt_mat(self):
   #    lt = np.array([])
  
   #    prev_de = 1
   #    l = 0
  
   #    for el in range(self.len-1):
   #     el += 1
   #     if el == self.m +1 + prev_de or el == 1:
   #      prev_de = el
   #      l += 1
   #      lt = np.append(lt,1)
       
   #     elif el == self.m + prev_de and l != 0 and l != 3 or l == 2:
   #       for i in range(l):
   #        lt = np.append(lt,str(l))
   #       if l == 2:
   #         l += 1
   #     else:
   #      lt = np.append(lt,0)
    
   #    lt = lt.reshape(self.m,self.m)               
   #    return lt
        
   #  def ut_mat(self):
   #    ut = np.array([])
   #    # Ai = self.A.flatten()
   #    # len = Ai.shape[0]
   #    # m = self.A.shape[0]
  
   #    for el in range(self.len):
   #     if el%self.m == 0:
   #       d =  el//self.m
   #       for i in range(d):
   #        ut = np.append(ut,0)
   #     else:
   #      ut = np.append(ut,str(el))

   #     el += 1

   #    ut = ut.reshape(self.m,self.m)
   #    return ut
    
   #  @staticmethod
    def identity(self):
      I = np.array([])

      prev_de = 1
  
      for el in range(self.len):
       el += 1
       if el == self.m +1 + prev_de or el == 1:
        prev_de = el
        I = np.append(I,1)
       else:
        I = np.append(I,0)
    
      I = I.reshape(self.m,self.m)
      
      return I

    def mat_mul(self,mat,other):
      if mat.shape[1] == mat.shape[0]:
        return mat@other
      elif  mat.shape[1] == mat.shape[1]:
        return (mat@other.T).T
      elif  mat.shape[0] == mat.shape[1]:
        return (mat.T@other).T
      elif  mat.shape[0] == mat.shape[0]:
        return (mat.T@other).T
      else:
        print("can't multiply check the shapes and try again!")

    
    def cij(self):
      lt_mat = self.identity()
      ut_mat = self.identity()
      # AB = np.array([])
      ni = 0
      nj = 0

      Ash = lt_mat.shape[1]
      Osh = ut_mat.shape[0]

      while nj < Osh:
       while ni < Ash:
        sum = 0
        for i,j in zip(lt_mat[nj,:],ut_mat[:,ni]):
       #   if isinstance(i,float) and isinstance(j,float):
          sum += i*j

        aij = self.A[ni][nj] 

        #solvin upr tr n lowr tr val yeilding eqs
        if nj < ni and nj == ni - 1 and ni == Ash:
           lt_mat[ni][nj] = sum // aij
           
        elif nj < ni:#and nj != ni - 1 and ni != Ash
           lt_mat[ni][nj] = (aij - sum)//lt_mat[nj][nj]
        elif (ni == nj != 0) or (nj > ni and nj == ni + 1 and ni == Ash-1):
           ut_mat[ni][nj] = aij - sum
        else:
           ut_mat[ni][nj] = aij

        #plotting the transformed basis vectors and squares in the respective axes

        self.basis_n_sqs_i.vec(lt_mat,self.basis_n_sqs_i.bss,lu_dec.ax["B"],2)
        self.basis_n_sqs_i.vec(ut_mat,self.basis_n_sqs_i.bss,lu_dec.ax["D"],2)

        self.basis_n_sqs_i.sq(lt_mat,self.basis_n_sqs_i.sq_o_basis,lu_dec.ax["C"],2)
        self.basis_n_sqs_i.sq(ut_mat,self.basis_n_sqs_i.sq_o_basis,lu_dec.ax["D"],2)


        self.basis_n_sqs_i.sq()
        ni += 1
      nj += 1
      print(ut_mat)
      print(lt_mat)
      
      # AB = np.append(AB,sum)  
      # ABr = AB.reshape(Ash,Osh)
      # return ABr

    class basis_n_sqs():
       bss = None 
       def __init__(self, lu_dec_instance):
         self.outer = lu_dec_instance
         self.list_e = []

       def basis_vecs(self):
        shpe = self.outer.A.shape[0]

        b = 1
        null_vec = np.zeros((shpe,1))
      #   np.append(self.list_e,null_vec)
        for i in range(shpe):
         self.__class__.bss = null_vec.copy();self.__class__.bss[i] = 1
         while b <= 2:                                                  #use self.__class__ instead of basis_n_sqs. 
          type(self).bss = null_vec.copy();type(self).bss[b] = 0        #Since basis_n_sqs is a nested class, inside 
                                                                        #its methods you need to reference it via self.__class__       
        self.list_e = np.append(self.list_e,self.__class__.bss)

       def vec(self,tr,e,a,zo):
        argss = []

        if e.shape[0] == tr.shape[1]: 
         vecc = e@tr

         for i,sq in enumerate(vecc):
          argss = np.append(argss,[0,sq])

         a.quiver(argss[::2],argss[1::2],angles='xy',scale_units='xy',scale=1,zorder=zo)

        elif e.shape[1] != tr.shape[0]:
          vecc = (e@tr.T).T

        else:
          print("Error: The vector and matrix dimensions are not compatible for multiplication.")
        #   return None
        # return vecc

       def sq(self,sqs=None,mat=None,a=None):
         if sqs is None:
           sqs = self.outer.mat_mul(mat,self.list_e)
         for i,a,sq in enumerate(self.outer.__class__.ax,sqs):
          a.plot([[sq[0],sqs[i+1][0]],[sq[1],sqs[i+1][1]],[sq[2],sqs[i+1][2]]],zorder=1)
         lnt = len(sqs)
         while i < self.outer.A.shape[0]:
           for crnr in sqs[:lnt]:
            vec_sum = crnr + i[2]
            sqs = np.append(vec_sum,sqs)
           extnt = lnt
           for i,a,sq in enumerate(self.outer.__class__.ax,sqs[extnt:]):
             a.plot([[sq[0],sqs[i+1][0]],[sq[1],sqs[i+1][1]],[sq[2],sqs[i+1][2]]],zorder=1)
           extnt += 4
           i     += 1

       
       def sq_o_basis(self):
         sqs = []
         vec_sum = self.list_e[0]
         rang = 2
         for i in range(rang):
           if i == rang:
             vec_sum = vec_sum - self.list_e[i]
           else:
             vec_sum = vec_sum + self.list_e[i]
           sqs = np.append(sqs,vec_sum)
         sqs = np.append(sqs,self.list_e[0])
                 # [x1,x2],[y1,y2],[z1,z2]
         self.sq(sqs)
         return sqs
   #  basis(basis.bss)
A = np.array([[1,2,2],[3,4,5],[8,9,0]])

outer_class_i = lu_dec(A)
inner_class_i = outer_class_i.basis_n_sqs(outer_class_i)
inner_class_i.basis_vecs()
