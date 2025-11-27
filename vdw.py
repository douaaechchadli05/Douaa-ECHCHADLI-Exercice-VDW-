import numpy as np 
a_CO2=0.3658
b_CO2=4.267e-5
print(a_CO2)
T=300
P=50e5
R=8.314
A=1
B=-(b_CO2 + R*T/P)
C=a_CO2/P
D=-a_CO2*b_CO2/P
Volumes = np.roots([A,B,C,D])
print (Volumes)