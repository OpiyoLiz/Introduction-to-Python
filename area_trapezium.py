def area_trapezium(a,b,h):
    step1 = a + b
    step2 = step1*h
    step3 = 0.5 * step2
    return step3
#Test
print(area_trapezium(4,6,8))