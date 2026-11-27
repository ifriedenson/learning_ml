## summary
### Take data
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