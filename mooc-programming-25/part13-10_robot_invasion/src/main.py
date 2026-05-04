# WRITE YOUR SOLUTION HERE:
import pygame
import random

pygame.init()
window = pygame.display.set_mode((640, 480))

robot = pygame.image.load("src/robot.png")
velocity = 1
n = 10
clock = pygame.time.Clock()

points= {}
for i in range(n):
    x = random.randint(robot.get_width(), 640-robot.get_width())
    y = - random.randint(0,480)
    points[i] = (x,y)


while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit()

    window.fill((0, 0, 0))

    #point = points[random.randint(0,10)]
    #window.blit(robot, (point[0], point[1]))
    for i in range(n):
        p = points[i]
        window.blit(robot, (p[0], p[1]))

    
    pygame.display.flip()
    for i in range(n):
        p = points[i]
        p =  (p[0], p[1] + velocity) if (p[1]+ robot.get_height() + velocity) < 480 else (p[0] - velocity, p[1]) if p[0]< 320 else (p[0] + velocity, p[1])
   # points = [(p[0], p[1] + velocity) if (p[1]+ robot.get_height() + velocity) < 480 else (p[0] - velocity, p[1]) if p[0]< 320 else (p[0] + velocity, p[1])  for p in points ]
        
        points[i] = p
    
        
    clock.tick(60)
