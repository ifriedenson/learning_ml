import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

#1 ouput, 1 weight, 1 bias. Have enuron calculate its weighted input, apply the sigmoid function, and produce a prediction between 0 and 1
# NOT NEEDED FOR THIS FUNCTION
# calculate the error
    # give neuron an input with a known correct answer
    # compare its prediction iwth that answer using squared-error equation
# calculate gradients
    # implement the derivateives derived for weight and bias. These tell neuron how its parameters effect teh error
# Update the weight and bias
    #use gradient descent with a small learning rate.
    # recalculate prediction and error using the new parameters
# repeat this process over many times. Print prediction and error peridocially to see if learning is working

# first data:
fully_linear = (
    (0,0)
    (1,1),
    (2,2),
    (3,3),
    (4,4),
    (5,5),

)
exam_scores_studied = (
    (1.0,  22),  # Student 1
    (1.2,  25),  # Student 2
    (1.4,  27),  # Student 3
    (1.5,  29),  # Student 4
    (1.7,  31),  # Student 5
    (1.8,  34),  # Student 6
    (2.0,  35),  # Student 7
    (2.2,  38),  # Student 8
    (2.3,  39),  # Student 9
    (2.5,  42),  # Student 10
    (2.6,  43),  # Student 11
    (2.8,  46),  # Student 12
    (3.0,  47),  # Student 13
    (3.1,  49),  # Student 14
    (3.3,  52),  # Student 15
    (3.5,  54),  # Student 16
    (3.6,  55),  # Student 17
    (3.8,  58),  # Student 18
    (4.0,  59),  # Student 19
    (4.1,  61),  # Student 20
    (4.3,  64),  # Student 21
    (4.5,  65),  # Student 22
    (4.6,  67),  # Student 23
    (4.8,  70),  # Student 24
    (5.0,  71),  # Student 25
    (5.1,  73),  # Student 26
    (5.3,  75),  # Student 27
    (5.5,  77),  # Student 28
    (5.6,  78),  # Student 29
    (5.8,  81),  # Student 30
    (6.0,  82),  # Student 31
    (6.2,  84),  # Student 32
    (6.3,  85),  # Student 33
    (6.5,  87),  # Student 34
    (6.7,  89),  # Student 35
    (6.8,  90),  # Student 36
    (7.0,  92),  # Student 37
    (7.3,  94),  # Student 38
    (7.6,  96),  # Student 39
    (8.0,  99),  # Student 40
)
nearly_linear = (
    (1.0,  22),  # Student 1
    (2.0,  25),  # Student 2
    (3.0,  27),  # Student 3
    (4.0,  29),  # Student 4
    (5.0,  31),  # Student 5
    (6.0,  34),  # Student 6
    (7.0,  35),  # Student 7
    (8.0,  38),  # Student 8
    (9.0,  39),  # Student 9
    (10.0, 42), # Student 10
)
# start with current w and b
data = nearly_linear
#SETUP FOR THE TRAINING
learning_rate = .1Lots of times the pdfs that are imported have qr codes. PDF import needs to ignore QR codes.
1. Open obsidian with MCQ Tracker
2. Import the attatched pdf. WAIT until it fully imports and is verified, and use Opencode.
3. Review all imported md files to the original pdf. See where there are errors and patch the code.
4. Save this patched code to github as patched version number
5. Close obsidian fully and end the obsidian session and all obsidian files.
6. Repeat steps 1-5 until there are no errors and it imports this pdf perfectly.
7. Find other pdfs and test them using steps 1-6, until it can import single pdfs, mutliple pdfs in both normal and overnight modes. Test at least 10 pdfs.Lots of times the pdfs that are imported have qr codes. PDF import needs to ignore QR codes.
1. Open obsidian with MCQ Tracker
2. Import the attatched pdf. WAIT until it fully imports and is verified, and use Opencode.
3. Review all imported md files to the original pdf. See where there are errors and patch the code.
4. Save this patched code to github as patched version number
5. Close obsidian fully and end the obsidian session and all obsidian files.
6. Repeat steps 1-5 until there are no errors and it imports this pdf perfectly.
7. Find other pdfs and test them using steps 1-6, until it can import single pdfs, mutliple pdfs in both normal and overnight modes. Test at least 10 pdfs.

def squared_error(z, y):
    error = (y - z)
    squared_error = np.square(error)
    return squared_error

# while there is a significant change from each training round
# while the change is significant for w1 OR the change is significant for b1, 
while abs(new_w1 - w1) > 10**-6 or abs(new_b1 - b1) > 10**-6:
#while number_of_iterations < 1:
    w1 = new_w1
    b1 = new_b1

    #reset for each time it is trained and gets better
    gradient_w1 = 0
    gradient_b1 = 0
    number_of_countries = 0
    total_squared_error = 0

    print(f"w1: {w1}, b1: {b1}")

    #for each country in the dataset #x1 = happiness  #y1 = life expectancy (7.741, 81.7),  # Finland
    for x1, y1 in data:
        #predicta
        z1 = w1 * x1 + b1
        #calculate error
        total_squared_error += (y1-z1)**2
        print(f"total_squared_error: {total_squared_error}")
        #Linear regression stuff for gradients
        gradient_w1 += 2*(y1-(w1*x1+b1))*x1*(-1)
        gradient_b1 += (2*(y1-z1)*(-1))
        number_of_countries +=1
        print(f"gradient_w1: {gradient_w1}, gradient_b1: {gradient_b1}")



    gradient_w1_average = gradient_w1/number_of_countries
    gradient_b1_average = gradient_b1/number_of_countries

    print(f"gradient_w1_average: {gradient_w1_average}")
    print(f"gradient_b1_average: {gradient_b1_average}")
    #update w and b once
    new_b1 = b1 - gradient_b1_average*learning_rate
    print(f"new_b1: {new_b1}")
    new_w1 = w1 -  gradient_w1_average*learning_rate
    print(f"new_w1: {new_w1}")
    number_of_iterations +=1
    #repeat
print(f"weight: {w1}, bias: {b1}")
print(f"weight: {new_w1}, bias: {new_b1}")

print(number_of_iterations)


# Figure : top level container (window)
# Axes : the actual plot area
# Axis : the x and y axis
# Figure = canvas, Axes individual plot, Axis = x and y axis
y = []
x = []
for x1, y1 in data:
    y.append(y1)
    x.append(x1)

plt.figure(figsize=(10,10))
plt.scatter(x,y, alpha = 0.5)

x = np.linspace(0, 5, 100)
print(f" w1 = {w1}, b1 = {b1}")
print(f" w1*x = {w1*x}, b1 = {b1}")
y5= w1*x + b1

plt.plot(x, y5, color='red', label='Regression Line')
plt.grid(True, alpha=0.3)
plt.show()