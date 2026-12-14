santa_x = 0
santa_y = 0
robo_santa_x = 0
robo_santa_y = 0
santa_visited = {(0, 0)}
robo_santa_visited = {(0, 0)}
santa_turn = True

with open("Day3/input.txt") as f:
    for line in f:
        for char in line:
            if char == '^':
                if santa_turn:
                    santa_y += 1
                    santa_turn = False
                else:
                    robo_santa_y += 1
                    santa_turn = True
            elif char == 'v':
                if santa_turn:
                    santa_y -= 1
                    santa_turn = False
                else:
                    robo_santa_y -= 1
                    santa_turn = True
            elif char == '>':
                if santa_turn:
                    santa_x += 1
                    santa_turn = False
                else:
                    robo_santa_x += 1
                    santa_turn = True   
            elif char == '<':
                if santa_turn:
                    santa_x -= 1
                    santa_turn = False
                else:
                    robo_santa_x -= 1
                    santa_turn = True
                
            robo_santa_visited.add((robo_santa_x, robo_santa_y))
            santa_visited.add((santa_x, santa_y))
print(santa_visited.union(robo_santa_visited))
print(len(santa_visited.union(robo_santa_visited)))
