# WRITE YOUR SOLUTION HERE:
import pygame
import random

pygame.init()
window = pygame.display.set_mode((640, 480))

rock = pygame.image.load("src/rock.png")
robot = pygame.image.load("src/robot.png")
TEXT_COLOR = (255, 0, 0)
font = pygame.font.SysFont("arial", 28, bold=True)
velocity = 0.4
n = 5

clock = pygame.time.Clock()

points= {}
for i in range(n):
    x = random.randint(rock.get_width(), 640-rock.get_width())
    y = - random.randint(0,480)
    points[i] = (x,y)

x_robot = 0
y_robot = 480-robot.get_height()
to_right = False
to_left = False
score = 0

while True:
    for event in pygame.event.get():
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                to_left = True
            if event.key == pygame.K_RIGHT:
                to_right= True
        elif event.type == pygame.KEYUP:
            to_left = False
            to_right= False

        if event.type == pygame.QUIT:
            exit()
    
    if to_right and x_robot < 640 - robot.get_width() :
        x_robot += 2
    if to_left and x_robot > 0:
        x_robot -= 2
    

    for i in range(n):

        if i in list(points.keys()):
            p = points[i]
            if p[0] <= x_robot and  y_robot <= p[1]+rock.get_height():
                score += 1
                remove = points.pop(i, "None")

            elif p[1]+rock.get_height()>=480:
                for i in range(n):
                    x = random.randint(rock.get_width(), 640-rock.get_width())
                    y = -random.randint(0,480)
                    points[i] = (x,y)

                x_robot = 0
                y_robot = 480-robot.get_height()
                score = 0
            else:
                p =  (p[0], p[1] + velocity)
                points[i] = p
    
    window.fill((0, 0, 0))

    #point = points[random.randint(0,10)]
    #window.blit(robot, (point[0], point[1]))
    for i in range(n):
        if i in list(points.keys()):
            p = points[i]
            window.blit(rock, (p[0], p[1]))
    
    
    score_surf = font.render(f"Score: {score}", True, TEXT_COLOR)
    score_rect = score_surf.get_rect(topright=(640 - 16, 14))
    window.blit(score_surf, score_rect)

    window.blit(robot, (x_robot, y_robot))     

    pygame.display.flip()
     
    clock.tick(60)