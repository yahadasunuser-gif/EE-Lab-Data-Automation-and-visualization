import numpy as np
import matplotlib.pyplot as plt

data_set = np.genfromtxt('data.csv',delimiter=',',
                         skip_header=1,filling_values=0)
# print(data_set)
voltages = data_set[:,0]
currents = data_set[:,1]
# print(voltages)
# print(current)

resistance = voltages / currents
# print(resistance)
final_result = np.column_stack((data_set, resistance))

# Save the new file with a header
header_text = "Voltage(V),Current(A),Resistance(Ohm)"
np.savetxt('data_results.csv', final_result, delimiter=',',
            header=header_text, comments='', fmt='%.3f')     # saving a new file with the
                                                             # new data coumn resistance

plt.title('Volatge Vs Current')
plt.plot(currents,voltages,label='Resistance',
         color='red',marker='.',markersize=8)

plt.legend()
plt.grid()

# Axis labelling
plt.xlabel('Current(A)')
plt.ylabel('Volatge(V)')

# matching the exact values
plt.xticks(currents)
plt.yticks(voltages)

plt.savefig(r'E:\University\Python programming\git project 1\lab_results.png', dpi=300)
plt.show()

