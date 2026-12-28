import numpy as np 
import matplotlib.pyplot as plt

Vo = 30.0
g = 9.81
angles = [30,45,60]

plt.figure(figsize=(8,5))

for angle in angles:
    theta = np.radians(angle)
    t_flight = (2*Vo*np.sin(theta))/g
    t = np.linspace(0, t_flight,100)

    x = Vo * np.cos(theta)*t
    y = Vo * np.sin(theta)*t - 0.5 * g * t**2  

plt.plot(x, y, label=f"{angle}", linewidth=3)

plt.title("Projectile Trajectory at Different Launch Angles")
plt.xlabel("distance (m)")
plt.ylabel("Height (m)")
plt.legend(-)
plt.grid(True)
plt.show()
