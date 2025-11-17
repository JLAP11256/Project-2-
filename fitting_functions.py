def linear(m, x, b):
    y = (m*x) + b
    return y

def slope_units(x_units, y_units):
    return y_units + "/" + x_units.rstrip('s') 

def print_equation(m, b, y_units, x_units):
    print("The equation of the line is y = ", m, slope_units(x_units, y_units), "+", b)
    
