import pandas as pd
import numpy as np
from scipy.signal import find_peaks

data = pd.read_csv("inductor_afladning.csv", comment="#")

t = pd.to_numeric(data["Time (s)"], errors="coerce")
u = pd.to_numeric(data["Channel 1 (V)"], errors="coerce")

gyldige = t.notna() & u.notna()
t = t[gyldige]
u = u[gyldige]

peaks, _ = find_peaks(
    u,
    prominence=0.1
)

peak_times = t.iloc[peaks].to_numpy()

# Afstand mellem nabotoppe
perioder = np.diff(peak_times)

#print("Perioder:", perioder)
print("Gennemsnitlig periode:", np.mean(perioder))

# Dæmpet frekvens
f_d = 1 / np.mean(perioder)
print("Dæmpet frekvens:", f_d, "Hz")

import matplotlib.pyplot as plt

plt.plot(t, u)
plt.plot(t.iloc[peaks], u.iloc[peaks], "ro")
plt.show()
