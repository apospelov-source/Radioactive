import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import curve_fit
#Глубина
z=np.array([35, 25, 15, 5, -5, -15, -25, -35, -45, -55, -65, -75, -85, -95, -105, -115, -125, -135, -145, -155])
#Радиоактивность
rad=np.array([4, 4, 4, 4, 4, 6, 7, 10, 12, 24, 62, 150, 180, 150, 70, 35, 19, 10, 8, 8])
#Подбор без логарифма
def formula(z,x0,z0,S0,K,r0):
    R=np.sqrt(x0**2+(z-z0)**2)
    return  K*np.exp(-R/r0)/R**2 + S0
m=curve_fit(formula, z, rad,p0=[20, -55, 4, 100000, 20],maxfev=100000)[0]
x0,z0,S0,K,r0=m
zn=np.linspace(-155,35,10000)
t=formula(zn,x0,z0,S0,K,r0)
plt.plot(zn,t,color='red',label='S')
#Подбор с логарифмом
def formulaLG(z,x0,z0,S0,K,r0):
    R=np.sqrt(x0**2+(z-z0)**2)
    return  np.log(K*np.exp(-R/r0)/R**2 + S0)
u=curve_fit(formulaLG, z, np.log(rad),p0=[20, -100, 4, 100000, 50],maxfev=100000)[0]
zp=np.linspace(-155,35,10000)
x0,z0,S0,K,r0=u
l=np.exp(formulaLG(zp,x0,z0,S0,K,r0))
plt.plot(zp,l,color='purple',label='ln(S)')
#График
plt.scatter(z,rad)
plt.legend()
plt.xlabel('x,М',x=1,y=0,fontsize=12)
plt.ylabel('y,мкР/ч',x=0,y=1,fontsize=12,rotation=0)
plt.show()
# 4 пункт
#без логарифма
x0,z0,S0,K,r0=m
t=formula(z,x0,z0,S0,K,r0)
j=rad-t
v=np.sqrt(np.sum(j**2))
print(v)
#с логарифмом
x0,z0,S0,K,r0=u
l=np.exp(formulaLG(z,x0,z0,S0,K,r0))
j=rad-l
v=np.sqrt(np.sum(j**2))
print(v)