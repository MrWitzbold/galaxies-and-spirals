import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

a = 0
b = 0.05
theta = np.linspace(0, 20*np.pi, 2000)

max_radius = a + b * max(theta)

fig, ax = plt.subplots(figsize=(6,6))
ax.axis("on")

circle = plt.Circle((0, 0), max_radius, color="#050510", zorder=0)
ax.add_artist(circle)

line, = ax.plot([], [], color="#1E6F78", linewidth=5, zorder=1)
line2, = ax.plot([], [], color="#00BFFF", linewidth=5, zorder=1)
line3, = ax.plot([], [], color="#00BFFF", linewidth=5, zorder=1)

def animate(frame):
    wiggle_amplitude = 0.05
    wiggle_frequency = 5
    r = a + b * theta + wiggle_amplitude * np.sin(wiggle_frequency * theta + frame*0.1)
    x = r * np.cos(theta)
    y = r * np.sin(theta)
    
    r2 = a + b * theta + wiggle_amplitude * np.cos(wiggle_frequency * theta + frame*0.1)
    y2 = r2 * np.cos(theta + 0.5)
    
    line.set_data(x, y)
    line2.set_data(x, y2)
    return line, line2

# Create animation
ani = FuncAnimation(fig, animate, frames=2000, interval=25, blit=True)

plt.show()
