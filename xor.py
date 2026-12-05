import numpy as np
from datastuff import *
import numpy as np
# start with current w and b
e = np.e
def sigmoid(z):
    return 1 / (1 + np.exp(-z))
def squared_error(yHat, y):
    error = (y - yHat)
    squared_error = np.square(error)
    return squared_error

#set random weights and biases

ax2_bx1_w = np.random.random()
ax1_bx2_w = np.random.random()
ax2_bx2_w = np.random.random()
ax1_bx1_w = np.random.random()
bx1_b = np.random.random()
bx2_b = np.random.random()
bx1_cx1_w = np.random.random()
bx2_cx1_w = np.random.random()
cx1_b = np.random.random()


#set initial data
epochs = 0
data = XOR
learning_rate = .10

# for many iterations
while epochs < 100000:
    loss = 0
    #set the weights and biases to the new weights and biases
    # reset data
    datasize = 0
    total_squared_error = 0

    #reset total gradients
    gT_ax1_bx1_w = 0
    gT_ax2_bx1_w =0
    gT_ax1_bx2_w =0
    gT_ax2_bx2_w =0

    gT_bx1_b = 0
    gT_bx2_b =0

    gT_bx1_cx1_w =0
    gT_bx2_cx1_w =0
    gT_cx1_b =0

    for ax1, ax2, cx1_actual in data:
    #For every data point
        #calculate predicted values
        bx1_z = ax1 * ax1_bx1_w + ax2 * ax2_bx1_w + bx1_b
        bx2_z = ax1 * ax1_bx2_w + ax2 * ax2_bx2_w + bx2_b
        #squish it!
        bx1 = sigmoid(bx1_z)
        bx2 = sigmoid(bx2_z)
        #Calculate sigmoid stuff
        cx1_z = bx1 * bx1_cx1_w + bx2 * bx2_cx1_w + cx1_b
        cx1 = sigmoid(cx1_z)

        total_squared_error += squared_error(cx1, cx1_actual)
        loss_g = 2*(cx1 - cx1_actual)
        sigmoid_g_c = sigmoid(cx1_z)*(1-sigmoid(cx1_z))
        b1_term_g  = bx1_cx1_w * sigmoid(bx1_z) * (1- sigmoid(bx1_z))
        b2_term_g = bx2_cx1_w * sigmoid(bx2_z) * (1- sigmoid(bx2_z))
        c_term_g = sigmoid_g_c * loss_g

        c_term_g_times_b1_term_g = c_term_g * b1_term_g
        c_term_g_times_b2_term_g = c_term_g * b2_term_g

    #calculate gradients per point and add them to the total gradients
        gT_ax1_bx1_w += c_term_g_times_b1_term_g * ax1
        gT_ax2_bx1_w += c_term_g_times_b1_term_g * ax2
        gT_ax1_bx2_w += c_term_g_times_b2_term_g * ax1
        gT_ax2_bx2_w += c_term_g_times_b2_term_g * ax2

        gT_bx1_b     += c_term_g_times_b1_term_g
        gT_bx2_b     += c_term_g_times_b2_term_g

        gT_bx1_cx1_w += c_term_g * (bx1)
        gT_bx2_cx1_w += c_term_g * (bx2)

        gT_cx1_b += c_term_g


        datasize += 1


    # calculate error

    #calculate average gradients
    gA_ax1_bx1_w = gT_ax1_bx1_w / datasize
    gA_ax2_bx1_w = gT_ax2_bx1_w / datasize
    gA_ax1_bx2_w = gT_ax1_bx2_w / datasize
    gA_ax2_bx2_w = gT_ax2_bx2_w / datasize
    gA_bx1_b = gT_bx1_b / datasize
    gA_bx2_b = gT_bx2_b / datasize
    gA_bx1_cx1_w = gT_bx1_cx1_w / datasize
    gA_bx2_cx1_w = gT_bx2_cx1_w / datasize
    gA_cx1_b = gT_cx1_b / datasize

    #calculate new gradients based on averages

    ax1_bx1_w = ax1_bx1_w - gA_ax1_bx1_w * learning_rate
    ax1_bx1_w = ax1_bx1_w - gA_ax1_bx1_w * learning_rate
    ax2_bx1_w = ax2_bx1_w - gA_ax2_bx1_w * learning_rate
    ax1_bx2_w = ax1_bx2_w - gA_ax1_bx2_w * learning_rate
    ax2_bx2_w = ax2_bx2_w - gA_ax2_bx2_w * learning_rate

    bx1_b = bx1_b - gA_bx1_b * learning_rate
    bx2_b = bx2_b - gA_bx2_b * learning_rate

    bx1_cx1_w = bx1_cx1_w - gA_bx1_cx1_w * learning_rate
    bx2_cx1_w = bx2_cx1_w - gA_bx2_cx1_w * learning_rate

    cx1_b = cx1_b - gA_cx1_b * learning_rate

    #print loss
    loss = total_squared_error/datasize
    print(loss)

    epochs +=1




print(f"ax1_bx1_w= {ax1_bx1_w}, ax2_bx1_w= {ax2_bx1_w}, ax1_bx2_w= {ax1_bx2_w}, ax2_bx2_w:={ax2_bx2_w} bx1_b= {bx1_b}, bx2_b= {bx2_b}, bx1_cx1_w= {bx1_cx1_w}, bx2_cx1_w= {bx2_cx1_w}, cx1_b= {cx1_b}, epochs= {epochs}, loss= {loss}, learning_rate = {learning_rate}")