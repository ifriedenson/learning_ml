import numpy as np
import matplotlib.pyplot as plt
import math
import pandas as pd

def squared_error(z, y):
    error = (y - z)
    squared_error = error ** 2
    return squared_error

def step(z1):
    if z1 < 0:
        return 0
    elif z1 == 0:
        return 1
    elif z1 > 0:
        return 1

def sigmoid(z1):
    return 1 / (1 + math.exp(-z1))
# set parameters

w1 = 0
b1 = 0
new_w1 = 3
new_b1 = 10
data =
learning_rate = .001
n = 0
while abs(w1 - new_w1) > 0.00001 or abs(b1 - new_b1) > 0.00001:

    w1 = new_w1
    b1 = new_b1

    gw1 = 0
    gb1 = 0
    number_of_countries = 0
    # total_squared_error = 0

    for x1, y1 in data:
        print(f"{x1}, {y1}")
        z1 = w1 * x1 + b1
        print(f" equation: {w1}x+{b1}")
        # total_squared_error += squared_error(z1, y1)

        gw1 += 2 * (z1 - y1) * x1
        gb1 += 2 * (z1 - y1)
        number_of_countries += 1

    gradient_w1_average = (gw1 / number_of_countries)
    gradient_b1_average = (gb1 / number_of_countries)

    print(f"gradientb1: {gradient_b1_average}, gradientw1: {gradient_w1_average}")

    # update w and b once
    new_b1 = b1 - gradient_b1_average * learning_rate

    new_w1 = w1 - gradient_w1_average * learning_rate

    n += 1

print(n)
print(f"y = {w1}x+{b1}")
# Figure : top level container (window)
# Axes : the actual plot area
# Axis : the x and y axis
# Figure = canvas, Axes individual plot, Axis = x and y axis
y = []
x = []
for x1, y1 in data:
    y.append(y1)
    x.append(x1)

plt.figure(figsize=(100, 100))
plt.scatter(x, y, alpha=0.5)
x_max = 0
x_min = 0
y_max = 0
y_min = 0
for x1, y1 in data:
    if x1 > x_max:
        x_max = x1
    elif x1 < x_min:
        x_min = x1
    if y1 > y_max:
        y_max = y1
    elif y1 < y_min:
        y_min = y1
range = (x_max - x_min)

x = np.linspace((x_min + .1 * range), (x_max + .1 * range), 100)

y5 = w1 * x + b1

plt.plot(x, y5, color='red', label='Regression Line')
plt.grid(True, alpha=0.3)
plt.show()