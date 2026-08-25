
import matplotlib.pyplot as plt
from thermo.eos import VDW
from thermo.eos import PR
import pandas as pd


### Params ####
Tc, Pc,omega =369.9, 4250000,0.152
T= 383.15

#### NIST ####
df = pd.read_table("Propane NIST data.txt")
df['Density (mol/m3)'] = df['Density (mol/m3)']/1000

# Iterates over the VDW __init__ Function which solves for Missing P,T, or V(This one in this case). for all pressures in the NIST.txt
df['VDWDensity'] = [1/(VDW(T=T, P=P, Tc=Tc, Pc=Pc).V_g) for P in df['Pressure (MPa)']]

#### Peng Robinson Time(same process for VDW) ####
df['PRDensity'] = [1/(PR(T=T, P=P, Tc=Tc, Pc=Pc, omega=omega).V_g) for P in df['Pressure (MPa)']]


df.plot(x="Pressure (MPa)", y=["VDWDensity", "PRDensity"])
plt.show()
