import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

"""
summary
    Take data
    For every point in the data find (predicted-actual)**2
    Add up this to a total sqaured error

    for x1, y1 in data:

        z1 = w1 * x1 + b1

        total_squared_error += squared_error(z1, y1)
        gradient_w1 += 2 * (y1 - z1) * x1 * (-1)
        gradient_b1 += (2 * (y1 - z1) * (-1))
        number_of_countries += 1


    gradient_w1_average = (gradient_w1/number_of_countries)
    gradient_b1_average = (gradient_b1/number_of_countries)
"""

fully_linear = (
    (0, 1),
    (1, 2),
    (2, 3),
    (3, 4),
    (4, 5),
    (5, 6),
)
exam_scores_studied = (
    (1.0, 22),  # Student 1
    (1.2, 25),  # Student 2
    (1.4, 27),  # Student 3
    (1.5, 29),  # Student 4
    (1.7, 31),  # Student 5
    (1.8, 34),  # Student 6
    (2.0, 35),  # Student 7
    (2.2, 38),  # Student 8
    (2.3, 39),  # Student 9
    (2.5, 42),  # Student 10
    (2.6, 43),  # Student 11
    (2.8, 46),  # Student 12
    (3.0, 47),  # Student 13
    (3.1, 49),  # Student 14
    (3.3, 52),  # Student 15
    (3.5, 54),  # Student 16
    (3.6, 55),  # Student 17
    (3.8, 58),  # Student 18
    (4.0, 59),  # Student 19
    (4.1, 61),  # Student 20
    (4.3, 64),  # Student 21
    (4.5, 65),  # Student 22
    (4.6, 67),  # Student 23
    (4.8, 70),  # Student 24
    (5.0, 71),  # Student 25
    (5.1, 73),  # Student 26
    (5.3, 75),  # Student 27
    (5.5, 77),  # Student 28
    (5.6, 78),  # Student 29
    (5.8, 81),  # Student 30
    (6.0, 82),  # Student 31
    (6.2, 84),  # Student 32
    (6.3, 85),  # Student 33
    (6.5, 87),  # Student 34
    (6.7, 89),  # Student 35
    (6.8, 90),  # Student 36
    (7.0, 92),  # Student 37
    (7.3, 94),  # Student 38
    (7.6, 96),  # Student 39
    (8.0, 99),  # Student 40
)
nearly_linear = (
    (1.0, 22),  # Student 1
    (2.0, 25),  # Student 2
    (3.0, 27),  # Student 3
    (4.0, 29),  # Student 4
    (5.0, 31),  # Student 5
    (6.0, 34),  # Student 6
    (7.0, 35),  # Student 7
    (8.0, 38),  # Student 8
    (9.0, 39),  # Student 9
    (10.0, 42),  # Student 10
)


def squared_error(z, y):
    error = (y - z)
    squared_error = error ** 2
    return squared_error

gdp_internet_life = (
    (63, 89, 79),  # United States
    (49, 87, 81),  # Germany
    (41, 89, 84),  # Japan
    (11, 81, 73),  # Russia
    (10, 57, 74),  # Mexico
    (9, 70, 76),   # Brazil
    (10, 65, 78),  # China
    (4, 40, 70),   # Indonesia
    (2, 20, 70),   # India
    (2, 15, 67),   # Pakistan
    (2, 28, 53),   # Nigeria
    (2, 26, 72),   # Bangladesh
)
# set parameters
w1 = 0
w2 = 0
b1 = 0
new_w1 = 3
new_w2 = 3
new_b1 = 10
data = gdp_internet_life
learning_rate = .0001
n = 0
while abs(w1 - new_w1) > 0.0000001 or abs(b1 - new_b1) > 0.0000001 or abs(w2 - new_w2) > 0.0000001:

    w1 = new_w1
    b1 = new_b1
    w2 = new_w2

    gw1 = 0
    gw2 = 0
    gb1 = 0
    number_of_countries = 0
    # total_squared_error = 0

    for x1, x2, y1 in data:
        #print(f"{x1}, {y1}")
        z1 = w1 * x1 + b1 + w2 * x2
        #print(f" equation: {w1}x+{b1}")
        # total_squared_error += squared_error(z1, y1)

        gw1 += 2 * (z1 - y1) * x1
        gb1 += 2 * (z1 - y1)
        gw2 += 2 * (z1 - y1) * x2
        number_of_countries += 1

    gradient_w1_average = (gw1 / number_of_countries)
    gradient_b1_average = (gb1 / number_of_countries)
    gradient_w2_average = (gw2 / number_of_countries)

    #print(f"gradientb1: {gradient_b1_average}, gradientw1: {gradient_w1_average}")

    # update w and b once
    new_b1 = b1 - gradient_b1_average * learning_rate
    new_w2 = w2 - gradient_w2_average * learning_rate
    new_w1 = w1 - gradient_w1_average * learning_rate

    n += 1
b1 = new_b1
w1 = new_w1
w2 = new_w2
print(n)
print(f"y = {w1}x+{b1}+{w2}*x2")
# Figure : top level container (window)
# Axes : the actual plot area
# Axis : the x and y axis
# Figure = canvas, Axes individual plot, Axis = x and y axis

"""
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
"""