total = 0
total_ribbon = 0


with open("Day2/presents.txt") as f:
    for line in f:
        print(repr(line))
        length, width, height = line.split("x")
        length = int(length)
        width = int(width)
        height = int(height)
        sides = [length, width, height]
        sides.sort()
        SArea = (2 * length * width) + (2 * width * height) + (2 * height * length)
        SmallestSide = sides[0] * sides[1]
        WrappingRibbon = sides[0] * sides[1] * sides[2]
        Bow = sides[0] + sides[0] + sides[1] + sides[1]
        total_ribbon += WrappingRibbon + Bow
        total += SArea + SmallestSide
        print("Surface Area:", SArea)
        print("Smallest Side Area:", SmallestSide)
        print("Total Wrapping Paper Needed:", total)
        print("Total amount of ribbon needed for all presents:", total_ribbon)
