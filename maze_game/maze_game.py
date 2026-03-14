import sys
from enum import Enum, auto


class MovementState(Enum):
    DEAD = auto()
    ALIVE = auto()
    GOAL = auto()

class Maze:
    def __init__(self, maze_filename: str) -> None:        
        maze_height, maze_width, player_location, goal_location, maze_walls = self.__construct_maze(maze_filename)
        self.maze_height = maze_height
        self.maze_width = maze_width
        self.player_location = player_location
        self.goal_location = goal_location
        self.maze_walls = maze_walls
        
        
    def display(self) -> None:
        maze = [[' '] * self.maze_width for _ in range(self.maze_height)]
        for row, col in self.maze_walls:
            maze[row][col] = "X"
        
        maze[self.goal_location[0]][self.goal_location[1]] = "$"
        maze[self.player_location[0]][self.player_location[1]] = "*"
        
        for maze_line in maze:
            print(''.join(maze_line))
        
    
    def __construct_maze(self, maze_filename: str) -> tuple[int, int, tuple[int, int], tuple[int, int], set[tuple[int, int]]]:
        with open(maze_filename, "r") as f:
            maze_lines: list[str] = f.readlines()
            maze_height = len(maze_lines)
            maze_width = len(maze_lines[0].strip("\n"))
            
            player_location: tuple[int, int] | None = None
            goal_location: tuple[int, int] | None = None
            maze_walls: set[tuple[int, int]] = set()
            
            for line_num, line in enumerate(maze_lines):
                formatted_line = line.strip("\n")
                if len(formatted_line) != maze_width:
                    raise ValueError("Inconsistent line widths")
                
                for char_num, char in enumerate(formatted_line):
                    match char:
                        case "X":
                            maze_walls.add((line_num, char_num))
                        case "*":
                            player_location = (line_num, char_num)
                        case "$":
                            goal_location = (line_num, char_num)
                        case " ":
                            pass
                        case _:
                            raise ValueError(f"Unkown item in maze: [{char}]")
            
            if player_location is None or goal_location is None:
                raise ValueError("No Player or Goal detected.")

            return (maze_height, maze_width, player_location, goal_location, maze_walls)
    
    def handle_movement(self, direction: str) -> MovementState:
        delta_x, delta_y = 0, 0
        match direction:
            case "w":
                delta_y -= 1
            case "s":
                delta_y += 1
            case "d":
                delta_x += 1
            case "a":
                delta_x -= 1
            case _:
                print("Unkown move")
        
        self.player_location = (self.player_location[0] + delta_y, self.player_location[1] + delta_x)
        if self.__is_invalid_location(self.player_location):
            return MovementState.DEAD

        if self.player_location == self.goal_location:
            return MovementState.GOAL
        
        
        
        return MovementState.ALIVE
        
    def __is_invalid_location(self, player_location: tuple[int, int]):
        row, col = player_location
        if row <= 0 or row >= self.maze_height - 1:
            return True
        if col <= 0 or col >= self.maze_width - 1:
            return True
        if player_location in self.maze_walls:
            return True
    
    

def main():
    if len(sys.argv) < 2:
        print("Usage: python maze_game.py <maze_file>", file=sys.stderr)
        sys.exit(1)
        
    maze_filename: str = sys.argv[1]
    maze: Maze = Maze(maze_filename)
    maze.display()
    while True:
        direction = input("Enter a direction (w a s d): ").lower()
        state = maze.handle_movement(direction)
        maze.display()
        if state == MovementState.DEAD:
            print("You have died.")
            return
        if state == MovementState.GOAL:
            print("You have won!")
            return
        
            
    


if __name__ == "__main__":
    main()

    
    
    