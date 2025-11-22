def circle(r):
    pi=3.14
    circle_circumference= 2*pi*r
    return circle_circumference
result = circle(int(input('radius = ')))
print('circumference of circle is',result)