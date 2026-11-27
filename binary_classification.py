import numpy as np
from datastuff import *
# start with current w and b
learning_rate = 100

def y_Hat_calculate(b1, w1, w2, x1, x2):
        z = b1 + w1 * x1 + w2 * x2
        fHat = sigmoid(z)
        return fHat

def sigmoid(z):
    return 1 / (1 + np.exp(-z))

def squared_error(yHat, y):
    error = (y - yHat)
    squared_error = np.square(error)
    return squared_error
sigmoidclass = [
    (0, 0, 0),
    (0, 1, 0),
    (1, 0, 0),
    (1, 1, 1)
]
w1 = 0
b1  = 0
w2 = 0

nb1 = 0.1
nw1 = 0.1
nw2 = 0.1

epochs = 0

data = orgate

# while abs(new_w1 - w1) > 0.0001 and abs(new_b1 - b1) >0.0001:\
while epochs < 100000:
#while abs(w1 - nw1) > 0.0000001 or abs(b1 - nb1) > 0.0000001 or abs(w2 - nw2) > 0.0000001:
#while abs(nw1 - w1) > 10**-6 or abs(nb1 - b1) > 10**-6 or abs(nw2-w2)>10**-6:
    w1 = nw1
    w2 = nw2
    b1 = nb1
    gw1T = 0
    gb1T = 0
    gw2T = 0

    gw1 = 0
    gb1 = 0
    gw2 = 0

    datasize = 0
    total_squared_error = 0

    for x1, x2, y1 in data:

        z = b1 + w1 * x1 + w2 * x2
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