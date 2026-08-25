import pandas as pd
import matplotlib.pyplot as plt

### Read in Data ###
dfProp = pd.read_table('Q4NISTPropaneData.txt')
dfHe = pd.read_table('Q4NISTHeliumData.txt')


dfCombined = pd.concat([dfProp['Pressure (MPa)'],
                        dfProp['Enthalpy (kJ/mol)'],
                        dfHe['Enthalpy (kJ/mol)']], axis=1)

dfCombined.columns.values[1] = 'Prop Enthalpy (kJ/mol)'
dfCombined.columns.values[2] = 'He Enthalpy (kJ/mol)'

dfCombined.plot(x='Pressure (MPa)', y=['Prop Enthalpy (kJ/mol)','He Enthalpy (kJ/mol)'])
plt.show()