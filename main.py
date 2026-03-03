import math
import matplotlib.pyplot as plt 
class OdometryCalculator:
    def __init__(self,r,L):
        self.x=0
        self.y=0
        self.teta=0
        self.L=L
        self.r=r
    def update(self,w_left,w_right,dt):
        v_left=w_left*self.r
        v_right=w_right*self.r
        d_left=v_left*dt
        d_right=v_right*dt
        ds=(d_left+d_right)/2
        dteta=(d_right-d_left)/self.L
        self.x=self.x +math.cos(self.teta+dteta/2)*ds
        self.y=self.y+math.sin(self.teta+dteta/2)*ds
        self.teta=self.teta+dteta
        return self.x ,self.y , self.teta
car=OdometryCalculator(0.1,0.5)
xs=[]
ys=[]
for i in range(500):
    x,y,teta=car.update(10,12,0.1)
    xs.append(x)
    ys.append(y)
plt.plot(xs,ys)
plt.axis("equal")
plt.show()





    