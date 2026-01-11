def findPath(maze, pos, table = [], memo = []):
    if 0 > pos[0] or pos[0] >= len(maze) or 0 > pos[1] or pos[1] >= len(maze[0]):
        return False
    else:
        if maze[pos[0]][pos[1]] == 1:
            maze[pos[0]][pos[1]] = -1
            if pos[0] == len(maze)-1 and pos[1] == len(maze[0])-1:
                table.insert(0, (pos[0], pos[1]))
                return table

            if findPath(maze, (pos[0] + 1, pos[1]), table) != False:
                table.insert(0, (pos[0], pos[1]))
                return table
            elif findPath(maze, (pos[0], pos[1] + 1), table) != False:
                table.insert(0, (pos[0], pos[1]))
                return table
            elif findPath(maze, (pos[0] - 1, pos[1]), table) != False:
                table.insert(0, (pos[0], pos[1]))
                return table
            elif findPath(maze, (pos[0], pos[1] - 1), table) != False:
                table.insert(0, (pos[0], pos[1]))
                return table
    return False

maze = [
[1, 0, 1, 1, 1],
[1, 1, 1, 0, 1],
[0, 0, 1, 0, 1],
[1, 1, 1, 0, 1],
[1, 0, 0, 0, 1]
]

solution = findPath(maze, (0,0))
 

if solution:
    print("Solution Path: "+str(solution))

    for i in solution:
        maze[i[0]][i[1]] = "*"
    print("Maze with Solution Path")
    for i in maze:
        for j in i:
            if isinstance(j, int) and j < 0:
                j = -j
            print(j, end=' ')
        print()
else:
    print("No solution exists for the maze.")