# WRITE YOUR SOLUTION HERE:
import pygame

pygame.init()
window = pygame.display.set_mode((640, 480))

robot = pygame.image.load("src/robot.png")
width = robot.get_width()-10
height = robot.get_height()

window.fill((0, 0, 0))
for i in range(10):
    for j in range(10):
        x = 50 + j*width +i*10 
        y= 100 + i*20
        window.blit(robot, (x,y))
pygame.display.flip()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit()
