# Площадь круга
def circle_area(radius, pi=3.14159):
    s = pi*radius**2
    return s
# Площадь прямоугольника
def rectangle_area(a, b):
    s = a*b
    return s
# Площадь треугольника
def triangle_area(base, height):
    s = (base*height)/2
    return s
def power(base, exp):
    if exp == 0:
        return 1
    return base * power(base, exp-1)
