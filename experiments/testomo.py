# class Test:
#     def __init__(self, val):
#         self.val = val
#         # self.testuniti = self.testunit()

#     # def double_of_even(self):
#     #     # de  =  self.testuniti.double(self.val)
#     #     print(de)
#     #     print("done")

# class testunit(Test):
#         def __init__(self):          
#             super().__init__(4) #makes __init__ of parent class accessible
#             print("donee")
#             self.value = self.val

#         def double(self):
#             print(self.value * 2)
        
#         def pf_Tt_var(self):
#             print(self.val)


# obj = testunit()
# obj.pf_Tt_var()
# obj.double()
# print("donnne")

# import matplotlib.pyplot as plt
# from matplotlib.text import Text
# # import numpy as np

# fig, ax = plt.subplots()

# # fig.supxlabel("X value")
# # fig.supylabel("Y value")

# # x = np.linspace(1,10,200)
# # y = np.linspace(1,10,200)

# # line, = plt.plot(x,y)

# # print(isinstance(line,))

# ax.scatter(
#        .2,.3

# )

# ax.text(
#     .2, .3,
#     "Point A",
#     ha='center',
#     va='bottom'
# )

# print(dir(Text))

# plt.show()

# import numpy as np
# import matplotlib.pyplot as plt

# fig = plt.figure(
         
# )

# def cube(   
#              a = fig.add_subplot(
#                 projection='3d'
#              ),
#              #vertices
#              v = np.asarray([
#                   (0, 0, 0),
#                   (1, 0, 0),
#                   (1, 1, 0),
#                   (0, 1, 0),
#                   (0, 0, 1),
#                   (1, 0, 1),
#                   (1, 1, 1),
#                   (0, 1, 1)
#                          ]),
#             #  mat = None
#                          ):

#     from mpl_toolkits.mplot3d.art3d import Poly3DCollection

#    # Edges
#     edges = [
#     (0,1), (1,2), (2,3), (3,0),   # bottom
#     (4,5), (5,6), (6,7), (7,4),   # top
#     (0,4), (1,5), (2,6), (3,7)    # vertical
#      ]

#     for i, j in edges:
#      x = [v[i][0], v[j][0]]
#      y = [v[i][1], v[j][1]]
#      z = [v[i][2], v[j][2]]
#      a.plot(x, y, z)


#     faces = [
#     [v[0], v[1], v[2], v[3]],  # bottom
#     [v[4], v[5], v[6], v[7]],  # top
#     [v[0], v[1], v[5], v[4]],  # front
#     [v[2], v[3], v[7], v[6]],  # back
#     [v[0], v[3], v[7], v[4]],  # left
#     [v[1], v[2], v[6], v[5]]   # right
#     ]

#     colors = [
#              'red',
#              'blue',
#              'green',
#              'yellow',
#              'orange',
#              'purple'
#               ]
    
#     cube = Poly3DCollection(faces,facecolors=colors)
    
#     cube.set_alpha(0.2)
    
#     b = a.add_collection3d(cube)

#     print(type(b))
#     # print(isinstance(cube,Poly3DCollection))

# cube()

# # plt.show()

# import numpy as np

# x = np.linspace(2,200,300)

# class innit:
#      def __init__(self,x,n,no_tvls):
#           self.t_vals = np.array([])
#           self.x = x
#           self.m = np.mean(x)
#           self.sqrtn = np.sqrt(n)
          
#           for _ in range(no_tvls):
#            smpl = np.random.choice(x,n)
#            self.t(np.mean(smpl),np.std(smpl,ddof=1))

#           self.plott()

#      @classmethod
#      def sm_passr(cls,x,n,no_tvls):
#          cls(x,n,no_tvls)
        

#      def t(self,sm,sd):
#        self.t_vals = np.append(self.t_vals,((sm-self.m)/(sd/self.sqrtn)))

#      def plott(self):
#        ax.clear()
#        ax.hist(self.t_vals,bins=30,edgecolor="black",density=True)

# from matplotlib.widgets import Slider,TextBox
# import matplotlib.pyplot as plt


# fig,ax = plt.subplots()

# plt.subplots_adjust(bottom=0.2)

# axs = plt.axes([0.2, 0.08, 0.6, 0.04])
# axt = plt.axes([0.2, 0.9, 0.6, 0.04])

# slider = Slider(
#                ax=axs,
#                label="no.of t-vals",
#                valmin=20,
#                valmax=10000,
#                valinit=2000,
#                valstep=100
# )

# textbox = TextBox(
#                 ax = axt,
#                 label="sample size - n(df=n-1)",
#                 initial=75
# )

# innit.sm_passr(x,25,1000)

# def slider_update(val):

#     innit.sm_passr(
#         x,
#         no_tvls=int(slider.val),
#         n=int(textbox.text)
#         )

#     fig.canvas.draw_idle()



# def submit_text(Text):
# #    if int(Text) <= 4000:
#     try:
#       innit.sm_passr(
#               x,
#               no_tvls=int(slider.val),
#               n=int(Text)
#               )
   
#     except ValueError:
#                 fig.text("invalid entry please enter a valid number")
# #    else:
# #        print("please enter a smaller number")

# slider.on_changed(slider_update)
# textbox.on_submit(submit_text)


# plt.show()

import numpy as np

x = np.linspace(-1,1,300)

# def f(x,mu=0,sigma=1):
#     return np.exp(-((x-mu)**2)/(2*sigma**2))/(sigma*np.sqrt(2*np.pi))

def f(x):
    return np.exp(x)

import matplotlib.pyplot as plt

y = f(x)
plt.plot(x, y)
plt.show()

# print(np.exp())