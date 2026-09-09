import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.widgets import Slider, Button
from motor import DCMotor
from pid import PID

# Simulation params
dt = 0.01
T = 10.0
n_steps = int(T / dt)

# Storage
time_data = np.linspace(0, T, n_steps)
theta_data = np.zeros(n_steps)
error_data = np.zeros(n_steps)

# Init motor + controller
motor = DCMotor()
pid = PID(Kp=10.0, Ki=1.0, Kd=0.5, setpoint=np.pi)

# Figure
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 6))
plt.subplots_adjust(right=0.72, hspace=0.35, bottom=0.15)

# Top plot: angle
line_theta, = ax1.plot([], [], label='Motor Angle', linewidth=2)
line_sp = ax1.axhline(y=np.pi, color='r', linestyle='--', alpha=0.5, label='Setpoint')
ax1.set_xlim(0, T)
ax1.set_ylim(-1, 5)
ax1.set_xlabel('Time (s)')
ax1.set_ylabel('Angle (rad)')
ax1.set_title('PID Motor Position Control')
ax1.legend(loc='upper left')
ax1.grid(True, alpha=0.3)

# Bottom plot: error
line_error, = ax2.plot([], [], color='orange', label='Error', linewidth=2)
ax2.set_xlim(0, T)
ax2.set_ylim(-5, 5)
ax2.set_xlabel('Time (s)')
ax2.set_ylabel('Error (rad)')
ax2.set_title('Tracking Error')
ax2.legend(loc='upper left')
ax2.grid(True, alpha=0.3)

# Sliders
slider_color = 'lightblue'
ax_kp = plt.axes([0.78, 0.68, 0.18, 0.03], facecolor=slider_color)
ax_ki = plt.axes([0.78, 0.61, 0.18, 0.03], facecolor=slider_color)
ax_kd = plt.axes([0.78, 0.54, 0.18, 0.03], facecolor=slider_color)
ax_sp = plt.axes([0.78, 0.47, 0.18, 0.03], facecolor=slider_color)

s_kp = Slider(ax_kp, 'Kp', 0.1, 50.0, valinit=10.0)
s_ki = Slider(ax_ki, 'Ki', 0.0, 10.0, valinit=1.0)
s_kd = Slider(ax_kd, 'Kd', 0.0, 5.0, valinit=0.5)
s_sp = Slider(ax_sp, 'Setpoint', 0.1, 2 * np.pi, valinit=np.pi)

# Reset button
ax_reset = plt.axes([0.78, 0.38, 0.18, 0.05])
btn_reset = Button(ax_reset, 'Reset', color='lightyellow', hovercolor='gold')

step = [0]

def reset_sim(event):
    motor.reset()
    pid.reset()
    theta_data[:] = 0
    error_data[:] = 0
    step[0] = 0
    line_theta.set_data([], [])
    line_error.set_data([], [])

btn_reset.on_clicked(reset_sim)

def update(frame):
    # Read current gains from sliders
    pid.Kp = s_kp.val
    pid.Ki = s_ki.val
    pid.Kd = s_kd.val
    pid.setpoint = s_sp.val

    # Update setpoint line
    line_sp.set_ydata([pid.setpoint, pid.setpoint])

    i = step[0]
    if i >= n_steps:
        # Loop: reset and start over
        motor.reset()
        pid.reset()
        step[0] = 0
        return line_theta, line_error

    # Run one step
    voltage = pid.compute(motor.theta, dt)
    voltage = max(-20, min(20, voltage))
    theta = motor.update(voltage, dt)

    # Store
    theta_data[i] = theta
    error_data[i] = pid.setpoint - theta

    # Update plots
    line_theta.set_data(time_data[:i+1], theta_data[:i+1])
    line_error.set_data(time_data[:i+1], error_data[:i+1])

    step[0] += 1
    return line_theta, line_error

ani = FuncAnimation(fig, update, frames=n_steps + 1, interval=dt * 1000, blit=False, repeat=True)

plt.show()
