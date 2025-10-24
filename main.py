import pygame
import sys


class main:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((600, 390))
        pygame.display.set_caption("app")
        self.font = pygame.font.SysFont(None, 30)
        self.running = True
        self.tile_size = 30
        self.pac_x = 1
        self.pac_y = 1
        self.pac_dx = 0
        self.pac_dy = 0
        self.clock = pygame.time.Clock()
        self.ghost_speed = pygame.time.Clock()
        self.score = 0      
        self.ghosts = [
            {"x": 18, "y": 1, "color": (255, 0, 255)},   
          
            {"x": 18, "y": 10, "color": (255, 165, 0)},
        ]

    def draw_pacman(self):
        pygame.draw.circle(self.screen, (255, 0, 0),
                           (self.pac_x * self.tile_size + self.tile_size // 2,
                            self.pac_y * self.tile_size + self.tile_size // 2),
                           self.tile_size // 3 - 3)
        
    def draw_ghosts(self):
       for ghost in self.ghosts:
        pygame.draw.circle(
            self.screen,
            ghost["color"], 
            (ghost["x"] * self.tile_size + self.tile_size // 2,
             ghost["y"] * self.tile_size + self.tile_size // 2),
            self.tile_size // 3 - 2
        )
    


    def move_ghosts(self, maze):
       for ghost in self.ghosts:
        dx = self.pac_x - ghost["x"]
        dy = self.pac_y - ghost["y"]

        move_x = 1 if dx > 0 else -1 if dx < 0 else 0
        move_y = 1 if dy > 0 else -1 if dy < 0 else 0

        if maze[ghost["y"]][ghost["x"] + move_x] != "#":
            ghost["x"] += move_x
        elif maze[ghost["y"] + move_y][ghost["x"]] != "#":
            ghost["y"] += move_y

    def draw_score(self):
       score_text = self.font.render(f"Score: {self.score}", True, (255, 255, 255))  
       self.screen.blit(score_text, (10, 10))  


    def move_pacman(self, maze):
        move_x = self.pac_x + self.pac_dx
        move_y = self.pac_y + self.pac_dy

        if maze[move_y][move_x] != '#':
            self.pac_x = move_x
            self.pac_y = move_y
        
            

    def  increase_score(self, maze):
         if maze[self.pac_y][self.pac_x] == ".":
             self.score += 1
             maze[self.pac_y][self.pac_x] = " "

    def calculation(self):
      for ghost in self.ghosts:
        if ghost["x"] == self.pac_x and ghost["y"] == self.pac_y:
            print("👻 Game Over!")
            self.running = False

             

    def draw_maze(self, maze):
        tile_size = self.tile_size
        for y, row in enumerate(maze):
            for x, tile in enumerate(row):
                if tile == "#":
                    pygame.draw.rect(self.screen, (0, 0, 255),
                                     (x * tile_size, y * tile_size, tile_size, tile_size))
                elif tile == ".":
                    pygame.draw.circle(self.screen, (255, 255, 0),
                                       (x * tile_size + tile_size // 2, y * tile_size + tile_size // 2), 5)

    def main(self):
        maze = [
            list("####################"),
            list("#........##........#"),
            list("#.####.#.##.#.####.#"),
            list("#.#  #.#....#.#  #.#"),
            list("#.#  #.######.#  #.#"),
            list("#.####........####.#"),
            list("#......########....#"),
            list("#.####........####.#"),
            list("#..  ..######..  ..#"),
            list("#.#  #.#....#.#  #.#"),
            list("#.#..#.#.##.#.#..#.#"),
            list("#........##........#"),
            list("####################"),
        ]

        while self.running:
            self.clock.tick(60)
            self.ghost_speed.tick(10)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False

                elif event.type == pygame.KEYDOWN:
                 
                    if event.key == pygame.K_w:
                        self.pac_dx, self.pac_dy = 0, -1
                    elif event.key == pygame.K_s:
                        self.pac_dx, self.pac_dy = 0, 1
                    elif event.key == pygame.K_a:
                        self.pac_dx, self.pac_dy = -1, 0
                    elif event.key == pygame.K_d:
                        self.pac_dx, self.pac_dy = 1, 0

            self.screen.fill((0, 0, 0))
            self.draw_maze(maze)
            self.draw_pacman()
            self.increase_score(maze)
            self.draw_score()
            self.draw_ghosts()
            self.move_ghosts(maze)
            self.calculation()
            self.move_pacman(maze)
            pygame.display.flip()

        pygame.quit()
        sys.exit()


if __name__ == "__main__":
    print(
        """
                                   V2.0
 
__________  _____  _________               _____          
\______   \/  _  \ \_   ___ \    _____    /  _  \   ____  
 |     ___/  /_\  \/    \  \/   /     \  /  /_\  \ /    \ 
 |    |  /    |    \     \____ |  Y Y  \/    |    \   |  \
 |____|  \____|__  /\______  / |__|_|  /\____|__  /___|  /
                 \/        \/        \/         \/     \/ 

"""
    )   

    app = main()
    app.main()
