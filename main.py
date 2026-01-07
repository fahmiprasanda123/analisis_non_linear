import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

# 1. Input Data
hari = np.array([10, 30, 50, 70, 90, 110, 130])
pasien = np.array([500, 2500, 12000, 28000, 45000, 55000, 59000])

# 2. Definisi Model Non-Linear Gompertz
def gompertz(t, A, B, C):
    return A * np.exp(-B * np.exp(-C * t))

# 3. Estimasi Parameter (Olah Data)
# p0 adalah tebakan awal: [Asimtot, Pergeseran, Laju]
popt, _ = curve_fit(gompertz, hari, pasien, p0=[60000, 5, 0.05])

# 4. Plotting
# Menampilkan hasil parameter
print(f"Hasil Estimasi Parameter:")
print(f"A (Asimtot/Maksimum): {popt[0]:.2f}")
print(f"B (Displacement): {popt[1]:.2f}")
print(f"C (Growth Rate): {popt[2]:.4f}")


hari_smooth = np.linspace(0, 150, 100)
pasien_pred = gompertz(hari_smooth, *popt)

plt.figure(figsize=(10, 6))
plt.scatter(hari, pasien, color='red', label='Data Aktual (Jurnal)')
plt.plot(hari_smooth, pasien_pred, label=f'Model Gompertz (Non-Linear)', color='blue')
plt.title('Plot Regresi Non-Linear: Pertumbuhan Pasien Covid-19')
plt.xlabel('Hari Ke-')
plt.ylabel('Jumlah Pasien')
plt.legend()
plt.grid(True)
plt.show()

