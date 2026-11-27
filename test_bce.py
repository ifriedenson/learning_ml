import numpy as np

def sigmoid(z):
    return 1 / (1 + np.exp(-z))



learning_rate = .001
if learning_rate == .001:
    b1= -7.062557639460909
    w1= 4.643441693464373
    w2= 4.643441693464373
    epochs: 100000

if learning_rate == .01:
    b1 = -2.4283524157995124
    w1 = 5.366959609146516
    w2 = 5.366959609146516
elif learning_rate == .1:
    b1 = -3.734780649276886
    w1 = 7.941632454931475
    w2 = 7.941632454931475
elif learning_rate == 1:
    b1 = -4.931692668508368
    w1 = 10.325723638667766
    w2 = 10.325723638667766



print(sigmoid(b1+w1*0+w2*0))

