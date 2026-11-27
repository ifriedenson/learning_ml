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


bx1 = bx1w1 * ax1 + bx1w2 * ax2 + bx1w3 * ax3 + bx1w0
bx2 = bx2w2 * ax1 + bx2w2 * ax2 + bx2w3 * ax3 + bx2w0
bx3 = bx3w2 * ax1 + bx3w2 * ax2 + bx3w3 * ax3 + bx3w0
bx4 = bx4w1 * ax1 + bx4w2*ax2 + bx4w3*ax3 + bx4w0
cx1 = cx1w1*bx1 + cx1w2*bx2 + cx1w3*bx3 + cx1w4*bx4 + cx1w0

print(cx1)

#do a lot of math