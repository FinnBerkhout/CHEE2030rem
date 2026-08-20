import matplotlib.pyplot as plt
import thermo
import pandas as pd

#### NIST ####
dfNIST = pd.read_table("Propane NIST data.txt")
### Van Der Waals EOS #####
eos_VDW= thermo.VDW(Tc=507.6, Pc=3025000, T=299., P=1E6)


print(eos_VDW.V)
#plt.plot(dfNIST["Pressure (MPa)"], dfNIST["Volume (l/mol)"])
#plt.ylabel('Volume (l/mol)')
#plt.xlabel('Pressure (MPa)')
#plt.show()

