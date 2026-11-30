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
print(circle_area(5))
print(rectangle_area(4, 6))
print(triangle_area(10, 5))
