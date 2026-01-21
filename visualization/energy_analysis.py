import matplotlib.pyplot as plt

normal_energy = [100]*24
smart_energy = [80 if 8 <= i <= 18 else 50 for i in range(24)]

plt.plot(normal_energy, label="Traditional Building")
plt.plot(smart_energy, label="Smart Building")
plt.xlabel("Hours")
plt.ylabel("Energy Consumption")
plt.legend()
plt.show()
