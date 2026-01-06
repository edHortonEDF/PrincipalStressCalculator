# -*- coding: utf-8 -*-
"""
Created on Tue Sep 23 10:47:00 2025

@author: horto1e
"""
import numpy as np
import pandas as pd
import sys
import matplotlib.pyplot as plt

path = ''
fname = 'StressComponents.csv'


stress = pd.read_csv(path+fname)
stress = pd.DataFrame.to_numpy(stress)
#stress = stress[:4,:]



#stress should be in the following order: 11,22,33,12,13,23
"""
s[0] = s11
s[1] = s22
s[2] = s33
s[3] = s12
s[4] = s13
s[5] = s23
"""
n_inc = np.size(stress,0)

principalstress = np.zeros([n_inc,3])

for inc in range(0,n_inc):
    s = stress[inc,:]
    A = 1
    B = s[0]+s[1]+s[2]
    C = s[0]*s[1] + s[1]*s[2] + s[0]*s[2] - s[3]**2 - s[4]**2 - s[5]**2
    D = s[0]*s[1]*s[2] + 2*s[3]*s[4]*s[5] - s[0]*s[5]**2 - s[1]*s[4]**2 - s[2]* s[3]**2

    p = C-(B**2)/3
    q = D-(B*C)/3+(2*B**3)/27
    
    discrim = -4*p**3 - 27*q**2
    if discrim < 0:
        print('discriminant is less than 0. Complex roots present')
        sys.exit()
    
    k = -q/2*(3/(-p))**1.5 
    
    theta = 1/3*np.arccos(k)
    
    y = 2*np.sqrt((-p)/3)
    
    y0 = y*np.cos(theta)
    y1 = y*np.cos(theta+2*np.pi/3)
    y2 = y*np.cos(theta+4*np.pi/3)
    
    x0 = -1*(y0 - B/3)
    x1 = -1*(y1 - B/3)
    x2 = -1*(y2 - B/3)
    x = [x0,x1,x2]
    x_abs = [x0,x1,x2]

    #remove nans and set up absolute array
    for i in range(0,3):
        if np.isnan(x[i]):
            x[i] = 0
        if x[i] < 0:
            x_abs[i] = x[i]*-1
    
    absoluteP = 0
    if absoluteP == 1:
        for i in range(0,3):
            index = np.argmax(x_abs)
            principalstress[inc,i] = x[index]
            x.remove(x[index])
            x_abs.remove(x_abs[index])
    else:
        for i in range(0,3):
            index = np.argmax(x)
            principalstress[inc,i] = x[index]
            x.remove(x[index])
            x_abs.remove(x_abs[index])
    
plt.figure(dpi=200)
for i in range(0,3):
    plt.plot(principalstress[:,i])
plt.legend(['Max','Mid','Min'])
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    