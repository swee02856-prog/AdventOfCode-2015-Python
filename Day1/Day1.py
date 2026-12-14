floor = 0

floorinput = input("Please enter the directions (use '(' to go up a floor and ')' to go down a floor): ")
variable = 0

for char in floorinput:
    if floor == -1:
        print(f"Santa reaches the basement is at character {variable}")
    if char == '(':
        floor += 1
        variable += 1
    elif char == ')':
        floor -= 1
        variable += 1

print(f"Final floor: {floor}")