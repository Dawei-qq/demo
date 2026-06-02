import math

for y in [1.5 - i*0.1 for i in range(30)]:
    line = ""
    for x in [i*0.05 for i in range(-30,30)]:
        if (x**2 + y**2 - 1)**3 - x**2 * y**3 <= 0:
            line += "*"
        else:
            line += " "
    print(line)