# %%
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

inductor = pd.read_csv("inductor_charging.csv")
capacitor = pd.read_csv("capacitor_charging.csv")


# %%
def coef_det(data, sim):
    ss_tot = np.sum((data - np.mean(data)) ** 2)
    ss_res = np.sum((data - sim) ** 2)
    return 1 - (ss_res / ss_tot)


print(
    f"r² for the inductor is {coef_det(inductor['Data (V)'], inductor['Sim (V)']):0.4f}"
)

print(
    f"r² for the capacitor is {coef_det(capacitor['Data (V)'], capacitor['Sim (V)']):0.4f}"
)


# %%
def me(data, sim):
    return np.mean(sim - data)


print(f"ME for inductor is {me(inductor['Data (V)'], inductor['Sim (V)']):0.4f}")

print(f"ME for capacitor is {me(capacitor['Data (V)'], capacitor['Sim (V)']):0.4f}")


# %%
def rmse(data, sim):
    return np.sqrt(np.mean((data - sim) ** 2))


print(f"RMSE for inductor is {rmse(inductor['Data (V)'], inductor['Sim (V)']):0.4f}")

print(f"RMSE for capacitor is {rmse(capacitor['Data (V)'], capacitor['Sim (V)']):0.4f}")

# %%
sns.lineplot(inductor, x="Time (s)", y="Sim (V)")
sns.lineplot(inductor, x="Time (s)", y="Data (V)")
plt.title("Inductor")
plt.show()

# %%
sns.lineplot(capacitor, x="Time (s)", y="Sim (V)")
sns.lineplot(capacitor, x="Time (s)", y="Data (V)")
plt.title("Capacitor")
plt.show()

# %%
sns.lineplot(inductor, x="Time (s)", y="Diff (V)")
plt.title("Inductor Residuals")
plt.show()

# %%
sns.lineplot(capacitor, x="Time (s)", y="Diff (V)")
plt.title("Capacitor Residuals")
plt.show()
