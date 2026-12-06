# PID Motor Simulator

> A Python script that simulates a PID controller driving a DC motor to a target position. You can tune the gains with sliders and watch the motor respond in real time. No hardware, no Arduino, just matplotlib and math.

`PROJ-07 · Control · Software · 2026`

**Tags:** `Control` · `Software`

![PID Motor Simulator](images/PID.gif)

- **Type:** Personal project
- **Language:** Python
- **Libraries:** matplotlib, numpy
- **Status:** Working

## Why a simulator

PID control is one of those things you read about in a textbook and think you understand, until you try to tune it on a real motor and it oscillates wildly or takes forever to reach the setpoint. I wanted a way to build intuition for what Kp, Ki, and Kd actually do, without needing a motor, a driver, and an oscilloscope. A Python simulation lets you tweak the gains, see the result immediately, and break things without burning out a MOSFET.

> // goal: build intuition for PID tuning without hardware.

## The PID algorithm

PID stands for Proportional-Integral-Derivative. It computes an output (voltage) based on three terms:

**PID output formula**

`output = Kp * error + Ki * integral(error * dt) + Kd * d(error)/dt`

**Proportional (P)**

`P = Kp * error`

Responds to "how far off are we right now?"

`Higher Kp = faster response, but can oscillate.`

**Integral (I)**

`I = Ki * sum(error * dt)`

Responds to "how long have we been off?"

Accumulates past errors to eliminate steady-state offset.

**Derivative (D)**

`D = Kd * (error - prev_error) / dt`

Responds to "are we getting closer or farther away?"

Dampens oscillations by opposing rapid changes.

## The motor model

The simulated plant is a simplified DC motor using Newton's second law for rotation. The motor has a moment of inertia (J), viscous friction (B), and a torque constant (K). The PID output is the voltage applied to the motor.

**Motor dynamics**

`J * alpha = K * V - B * omega`

`alpha = angular acceleration`

`omega = angular velocity`

`theta = angular position (what we care about)`

**Default parameters**

- **J (inertia):** 0.01 kg*m^2
- **B (friction):** 0.1 N*m*s/rad
- **K (torque constant):** 1.0
- **Setpoint:** pi rad (180 deg)
- **Default Kp:** 10.0
- **Default Ki:** 1.0
- **Default Kd:** 0.5
- **Voltage clamp:** [-20, +20] V

## How it works

The simulation runs in a loop at 10ms timesteps (dt = 0.01). Each frame:

1. Read the current Kp, Ki, Kd, and setpoint from the sliders.
2. Compute the PID output (voltage) based on the error between the motor's current angle and the target.
3. Clamp the voltage to [-20, +20] to simulate a real driver's limits.
4. Feed the voltage into the motor model to update position and velocity.
5. Plot the motor angle vs setpoint (top) and the tracking error (bottom).

After 1000 frames (10 seconds of simulated time), the animation resets and loops.

> // try cranking Kp to 50 and watch it oscillate. then add Kd to dampen it.

## What I learned

The most useful thing about this simulator is that it makes the PID terms tangible. Turn up Kp and you see the motor snap toward the setpoint but overshoot. Turn up Ki and the steady-state error disappears but it starts drifting. Turn up Kd and the oscillations die down but the response gets sluggish. You can feel the tradeoffs instead of just reading about them. This is the kind of tool I wish I had when I first learned about PID control.

## Specifications

**Software**
- **Language:** Python 3
- **Plotting:** matplotlib
- **Math:** numpy
- **Animation:** FuncAnimation

**Simulation**
- **Timestep:** 10 ms
- **Duration:** 10 s (loops)
- **Plant:** DC motor model
- **Clamp:** +/- 20 V

**Interface**
- **Kp slider:** 0.1 - 50.0
- **Ki slider:** 0.0 - 10.0
- **Kd slider:** 0.0 - 5.0
- **Setpoint:** 0.1 - 2pi

## Files
| File | Description |
| --- | --- |
| `.gitignore` | Git ignore rules |
| `motor.py` | Python source |
| `pid.py` | Python source |
| `README.md` | This file |
| `requirements.txt` | Python dependencies |
| `simulate.py` | Python source |

---

*Source files for this project. The files in this repository are the source of truth — open them in the tool listed above to inspect or edit the design.*
