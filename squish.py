import numpy as np
import matplotlib.pyplot as plt
import scipy
from scipy.stats import norm
from fitting_functions import *

data = np.loadtxt("marshmallow2.csv", delimiter = ",", encoding = 'utf8' ,dtype = str)

x = data[1:,0].astype(np.float32)
y = data[1:,1].astype(np.float32)

print("y = ",y)
print("x = ",x)

params, params_cov=scipy.optimize.curve_fit(linear, x, y)
slope = params[0]
intercept = params[1]

### exercise 1
#do a function called print_equation to print the result

print_equation(slope, intercept, "centimeters", "grams")
#The equation of the line is y =  -0.008065934967208754 centimeters/gram + 5.845714378356908


#Exercise 2
plt.figure()
plt.scatter(x, y, label='Data')
plt.plot(x, linear(x,slope,intercept), label = 'Linear Fit')
plt.legend(loc= 'best' )
plt.xlabel("grams")
plt.ylabel("centimeters")
plt.show()

#Exercise 3




