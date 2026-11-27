#TODO:
#find data and then have fun figuring this out based on the data



def y_Hat_calculate(w1, x1, b1):
    z = w1*x1+b1
    fHat = sigmoid(z)
    return fHat

def sigmoid(z):
    return 1 / (1 + np.exp(-z))


def squared_error(yHat, y):
    error = (y - yHat)
    squared_error = np.square(error)
    return squared_error

ax1 =2
ax2 =3
ax3 =4



bx1 = bx1w1 * ax1 + bx1w2 * ax2 + bx1w3 * ax3 + bx1w0
bx2 = bx2w2 * ax1 + bx2w2 * ax2 + bx2w3 * ax3 + bx2w0
bx3 = bx3w2 * ax1 + bx3w2 * ax2 + bx3w3 * ax3 + bx3w0
bx4 = bx4w1 * ax1 + bx4w2*ax2 + bx4w3*ax3 + bx4w0
cx1 = cx1w1*bx1 + cx1w2*bx2 + cx1w3*bx3 + cx1w4*bx4 + cx1w0

print(cx1)

import numpy as np
from datastuff import *
# start with current w and b
learning_rate = .01

def y_Hat_calculate(w1, x1, b1):
    z = w1*x1+b1
    fHat = sigmoid(z)
    return fHat

def sigmoid(z):
    return 1 / (1 + np.exp(-z))


def squared_error(yHat, y):
    error = (y - yHat)
    squared_error = np.square(error)
    return squared_error
bx1w0 = 1
bx1w1 = 1
bx1w2 = 1
bx1w3 = 1

bx2w0 = 1
bx2w1 = 1
bx2w2 = 1
bx2w3 = 1

bx3w0 = 1
bx3w1 = 1
bx3w2 = 1
bx3w3 = 1

bx4w0 = 1
bx4w1 = 1
bx4w2 = 1
bx4w3 = 1

cx1w0 = 1
cx1w1 = 1
cx1w2 = 1
cx1w3 = 1
cx1w4 = 1

n_bx1w0 = 0
n_bx1w1 = 0
n_bx1w2 = 0
n_bx1w3 = 0

n_bx2w0 = 0
n_bx2w1 = 0
n_bx2w2 = 0
n_bx2w3 = 0

n_bx3w0 = 0
n_bx3w1 = 0
n_bx3w2 = 0
n_bx3w3 = 0

n_bx4w0 = 0
n_bx4w1 = 0
n_bx4w2 = 0
n_bx4w3 = 0

n_cx1w0 = 0
n_cx1w1 = 0
n_cx1w2 = 0
n_cx1w3 = 0
n_cx1w4 = 0

epochs = 0

data = sigmoidclass

# while abs(new_w1 - w1) > 0.0001 and abs(new_b1 - b1) >0.0001:\
while epochs < 100000:
#while abs(w1 - nw1) > 0.0000001 or abs(b1 - nb1) > 0.0000001 or abs(w2 - nw2) > 0.0000001:
#while abs(nw1 - w1) > 10**-6 or abs(nb1 - b1) > 10**-6 or abs(nw2-w2)>10**-6:
    bx1w0 = n_bx1w0
    bx1w1 = n_bx1w1
    bx1w2 = n_bx1w2
    bx1w3 = n_bx1w3

    bx2w0 = n_bx2w0
    bx2w1 = n_bx2w1
    bx2w2 = n_bx2w2
    bx2w3 = n_bx2w3

    bx3w0 = n_bx3w0
    bx3w1 = n_bx3w1
    bx3w2 = n_bx3w2
    bx3w3 = n_bx3w3

    bx4w0 = n_bx4w0
    bx4w1 = n_bx4w1
    bx4w2 = n_bx4w2
    bx4w3 = n_bx4w3

    cx1w0 = n_cx1w0
    cx1w1 = n_cx1w1
    cx1w2 = n_cx1w2
    cx1w3 = n_cx1w3
    cx1w4 = n_cx1w4

    #Total gradients = 0

    gT_bx1w0 = 0
    gT_bx1w1 = 0
    gT_bx1w2 = 0
    gT_bx1w3 = 0

    gT_bx2w0 = 0
    gT_bx2w1 = 0
    gT_bx2w2 = 0
    gT_bx2w3 = 0

    gT_bx3w0 = 0
    gT_bx3w1 = 0
    gT_bx3w2 = 0
    gT_bx3w3 = 0

    gT_bx4w0 = 0
    gT_bx4w1 = 0
    gT_bx4w2 = 0
    gT_bx4w3 = 0

    gT_cx1w0 = 0
    gT_cx1w1 = 0
    gT_cx1w2 = 0
    gT_cx1w3 = 0
    gT_cx1w4 = 0
    #individual gradients = 0
    g_bx1w0 = 0
    g_bx1w1 = 0
    g_bx1w2 = 0
    g_bx1w3 = 0

    g_bx2w0 = 0
    g_bx2w1 = 0
    g_bx2w2 = 0
    g_bx2w3 = 0

    g_bx3w0 = 0
    g_bx3w1 = 0
    g_bx3w2 = 0
    g_bx3w3 = 0

    g_bx4w0 = 0
    g_bx4w1 = 0
    g_bx4w2 = 0
    g_bx4w3 = 0

    g_cx1w0 = 0
    g_cx1w1 = 0
    g_cx1w2 = 0
    g_cx1w3 = 0
    g_cx1w4 = 0

    datasize = 0
    total_squared_error = 0

    for ax1, ax2, ax3, y1 in data:
        bx1 = sigmoid(bx1w1 * ax1 + bx1w2 * ax2 + bx1w3 * ax3 + bx1w0)
        bx2 = sigmoid(bx2w2 * ax1 + bx2w2 * ax2 + bx2w3 * ax3 + bx2w0)
        bx3 = sigmoid(bx3w2 * ax1 + bx3w2 * ax2 + bx3w3 * ax3 + bx3w0)
        bx4 = sigmoid(bx4w1 * ax1 + bx4w2 * ax2 + bx4w3 * ax3 + bx4w0)
        cx1 = sigmoid(cx1w1 * bx1 + cx1w2 * bx2 + cx1w3 * bx3 + cx1w4 * bx4 + cx1w0)

        g_bx1w1 += 2*(bx1-)
        #predict
        z = b1 + w1*x1 + w2*x2
        yHat = sigmoid(z)
        gw1T += 2*(yHat-y1)*(yHat)*(1-yHat)*(x1)
        gw2T += 2*(yHat-y1)*(yHat)*(1-yHat)*(x2)
        gb1T += 2*(yHat-y1)*(yHat)*(1-yHat)
        #calculate error
        total_squared_error += squared_error(yHat, y1)

        datasize +=1
    #average 40 weighted gradients and 40 bias gradients
    #print(f"{b1}+{w1}*x1+{w2}*x2")
    gw1A= gw1T/datasize
    gb1A = gb1T/datasize
    gw2A = gw2T/datasize

    nb1 = b1 - gb1A*learning_rate
    nw1 = w1 - gw1A*learning_rate
    nw2 = w2 - gw2A*learning_rate
    print(total_squared_error/datasize)
    epochs +=1
    #repeat

b1 = nb1
w1 = nw1
w2 = nw2
print(f" b1: {b1}, w1: {w1}, w2: {w2}, epochs: {epochs}")
