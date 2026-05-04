# WRITE YOUR SOLUTION HERE:
import pygame

pygame.init()
window = pygame.display.set_mode((640, 480))

robot = pygame.image.load("src/ball.png")

x = 320
y = 240
velocityx = 3
velocityy = 3

clock = pygame.time.Clock()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit()

    window.fill((0, 0, 0))
    window.blit(robot, (x, y))
    pygame.display.flip()
    
    x += velocityx
    y += velocityy
    if velocityx > 0 and x+robot.get_width() >= 640:
        velocityx = -velocityx
    if velocityy > 0 and  y+robot.get_height()>=480:
        velocityy = -velocityy
    if velocityx < 0 and x <= 0:
        velocityx = -velocityx
    if velocityy < 0 and y <= 0:
        velocityy = -velocityy
    
    clock.tick(60)