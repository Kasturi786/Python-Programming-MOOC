# Complete your game here
import pygame
import random
import sys

WIDTH = 640
HEIGHT = 480
TEXT_COLOR = (255, 0, 0)
TEXT_COLOR_GREEN = (0,255,0)
N_COINS = 10
N_MONSTERS = 5
MONSTER_CATCH = False

class Game:
    def __init__(self):
        pygame.init()
        pygame.display.set_caption("Rain of Coins")
        self.window = pygame.display.set_mode((WIDTH, HEIGHT))
        self.font = pygame.font.SysFont("arial", 28, bold=True)
        self.clock = pygame.time.Clock()
        
        self.coin = pygame.image.load("src/coin.png")
        self.monster = pygame.image.load("src/monster.png")
        self.robot = pygame.image.load("src/robot.png")
        
        self.velocity = 0.5
        self.score = 0
        self.coins = {}
        self.monsters = {}
       
        coin_positions =  sample_positions(N_COINS,WIDTH,HEIGHT,self.coin.get_width(),self.coin.get_height())
        self.coins = {i: (coin_positions[i][0], -coin_positions[i][1]) for i in range(len(coin_positions))}
        monster_positions = sample_positions(N_MONSTERS,WIDTH,HEIGHT,self.monster.get_width(),self.monster.get_height())
        self.monsters = {i: (monster_positions[i][0], -monster_positions[i][1]) for i in range(len(monster_positions))}
    
        self.to_left = False
        self.to_right = False

        self.x_robot = 0
        self.y_robot = HEIGHT-self.robot.get_height()
    
    def init_the_game(self):
        self.score = 0
        coin_positions =  sample_positions(N_COINS,WIDTH,HEIGHT,self.coin.get_width(),self.coin.get_height())
        self.coins = {i: (coin_positions[i][0], -coin_positions[i][1]) for i in range(len(coin_positions))}
        
        monster_positions = sample_positions(N_MONSTERS,WIDTH,HEIGHT,self.monster.get_width(),self.monster.get_height())
        self.monsters = {i: (monster_positions[i][0], -monster_positions[i][1]) for i in range(len(monster_positions))}

        self.to_left = False
        self.to_right = False

        self.x_robot = 0
        self.y_robot = HEIGHT-self.robot.get_height()



    def blit(self):
            self.window.fill((173, 216, 230))
            font = pygame.font.SysFont("arial", 28, bold=True)
            score_surf = font.render(f"Score: {self.score}", True, TEXT_COLOR)
            score_rect = score_surf.get_rect(topright=(WIDTH - 16, 14))

            self.window.blit(score_surf, score_rect)

            if self.score == N_COINS:
                for i in list(self.monsters.keys()):
                    self.monsters.pop(i, "None")
                score_surf = font.render(f"You won the Game press ", True, TEXT_COLOR_GREEN)
                score_surf1 = font.render(f"SPACE button to satrt ", True, TEXT_COLOR_GREEN)
                score_surf2 = font.render(f"press the ESC to quite the game ", True, TEXT_COLOR)
                win_w, win_h = self.window.get_size()
                cx, cy = win_w // 2, win_h // 2
                line_h = font.get_height()
                spacing = int(line_h * 0.25)  
                rect1 = score_surf1.get_rect(center=(cx, cy))
                rect0 = score_surf.get_rect(center=(cx, rect1.centery - line_h - spacing))
                rect2 = score_surf2.get_rect(center=(cx, rect1.centery + line_h + spacing))
                self.window.blit(score_surf,  rect0)
                self.window.blit(score_surf1, rect1)
                self.window.blit(score_surf2, rect2)
                self.window.blit(self.robot, (-self.x_robot, -self.y_robot))
            else:
                self.window.blit(self.robot, (self.x_robot, self.y_robot))
            for p in self.coins.values():
              self.window.blit(self.coin,(p[0],p[1]))
            for p in self.monsters.values():
              self.window.blit(self.monster,(p[0],p[1]))

    def update_cordinates_coins_monsters(self):
        for i in list(self.coins.keys()):
            p = self.coins[i]
            if p[0] <= self.x_robot <=p[0]+self.coin.get_width() and  self.y_robot <= p[1]+self.coin.get_height():
                self.score += 1
                remove = self.coins.pop(i, "None")

            elif p[1] >= HEIGHT:
               self.coins[i] = (p[0], - random.randint(0,HEIGHT))
            else:
                p =  (p[0], p[1] + self.velocity)
                self.coins[i] = p
        
        for i in list(self.monsters.keys()):
            p = self.monsters[i]
            if p[0] <= self.x_robot <= p[0]+self.monster.get_width() and  self.y_robot <= p[1]+self.monster.get_height():
                exit()
            elif p[1] >= HEIGHT:
               self.monsters[i] = (p[0], - random.randint(0,HEIGHT))
            else:
                p =  (p[0], p[1] + self.velocity)
                self.monsters[i] = p
        
    
    def run(self):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_LEFT:
                        self.to_left = True
                    if event.key == pygame.K_RIGHT:
                        self.to_right= True
                    if event.key==pygame.K_SPACE:
                      self.init_the_game()
                      self.run()
                elif event.type == pygame.KEYUP:
                    self.to_left = False
                    self.to_right= False
                



                if event.type == pygame.QUIT:
                    exit()
                
            
            if self.to_right and self.x_robot < WIDTH - self.robot.get_width() :
                self.x_robot += 2
            if self.to_left and self.x_robot > 0:
                self.x_robot -= 2

            self.update_cordinates_coins_monsters()
            self.blit()
            pygame.display.flip()
            self.clock.tick(60)
        



def overlaps(a, b, w, h):
    ax, ay = a
    bx, by = b
    # Non-overlap if one is completely to the left/right or above/below the other
    return not (ax + w <= bx or bx + w <= ax or ay + h <= by or by + h <= ay)

def sample_positions(n, area_w, area_h, w, h, max_attempts=10000):
    rects = []
    attempts = 0
    while len(rects) < n and attempts < max_attempts:
        attempts += 1
        x = random.randint(0, area_w - w)
        y = random.randint(0, area_h - h)
        cand = (x, y)
        if all(not overlaps(cand, r, w, h) for r in rects):
            rects.append(cand)
    if len(rects) < n:
        raise RuntimeError("Could not place all rectangles without overlap.")
    return rects


def main():
    Game().run()

if __name__ == "__main__":
    main()