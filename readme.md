# Differential Drive Odometry

A Python implementation of wheel odometry for a differential drive robot. Estimates the robot's position (x, y, θ) by integrating wheel encoder data over time — no GPS required.

---

## What is Odometry?

Odometry answers the question: **"Where am I?"**

By tracking how much each wheel has rotated, we can estimate how far the robot has traveled and in which direction. It's the foundation of mobile robot localization.

---

## How It Works

The robot's state is described by a **pose**: `(x, y, θ)` — position and heading angle.

At each timestep, given left and right wheel angular velocities (`ω_left`, `ω_right`), the pose is updated as follows:

**1. Convert angular velocity to linear distance:**
```
d_left  = ω_left  × r × dt
d_right = ω_right × r × dt
```

**2. Compute displacement and heading change:**
```
Δs = (d_right + d_left) / 2
Δθ = (d_right - d_left) / L
```

**3. Update pose using the Midpoint Method:**
```
x  = x  + cos(θ + Δθ/2) × Δs
y  = y  + sin(θ + Δθ/2) × Δs
θ  = θ  + Δθ
```

Where:
- `r` — wheel radius (meters)
- `L` — wheelbase, distance between wheels (meters)
- `dt` — timestep (seconds)

### Why Midpoint, not Euler?

The simpler Euler method uses the heading angle at the **start** of each step. But the robot is turning throughout the step, so this introduces error that accumulates over time.

The **Midpoint Method** uses the heading at the **middle** of the step (`θ + Δθ/2`), which more accurately captures the curved path and significantly reduces drift.

---

## Usage

```python
from odometry import OdometryCalculator

robot = OdometryCalculator(r=0.1, L=0.5)

# Simulate: right wheel slightly faster → robot curves left
for _ in range(500):
    x, y, theta = robot.update(w_left=10, w_right=12, dt=0.1)

print(f"Final pose: x={x:.2f}, y={y:.2f}, θ={theta:.2f} rad")
```

---

## Visualization

The trajectory can be plotted with matplotlib:

```python
import matplotlib.pyplot as plt

robot = OdometryCalculator(r=0.1, L=0.5)
xs, ys = [], []

for _ in range(500):
    x, y, _ = robot.update(w_left=10, w_right=12, dt=0.1)
    xs.append(x)
    ys.append(y)

plt.plot(xs, ys)
plt.axis('equal')
plt.title('Robot Trajectory')
plt.xlabel('x (m)')
plt.ylabel('y (m)')
plt.show()
```


## Limitations

Odometry accumulates error over time due to:
- Wheel slip
- Uneven terrain
- Numerical integration error

In real systems, odometry is combined with GPS, IMU, or other sensors through **sensor fusion** to correct drift.

---

## Requirements

```
python >= 3.7
matplotlib
```

---

