import numpy as np


#returns coeffs for ro-opns - i++ each time accessed
class mat_maintainer:
    def __init__(self,A):
        self.A = A
        self.shp = self.A.shape[0]
        self.n = np.zeros_like(self.shp)
        self.it = iter(self.idntty_cols())


    def  __call__(self):
        return np.linalg.solve(self.A,self.it)
    
    def idntty_cols(self):
       i = 0

       ics = np.array([])
       while i != self.shp:
            x = self.n
            x[i] = 1
            ics = np.append(ics,x)
            i += 1
           






