# WRITE YOUR SOLUTION HERE:

# WRITE YOUR SOLUTION HERE:
# WRITE YOUR SOLUTION HERE:
import pygame

pygame.init()
window = pygame.display.set_mode((640, 480))

robot = pygame.image.load("src/robot.png")

x = 0
y = 480-robot.get_height()

x1 = 320
y1 = 480-robot.get_height()

to_right = False
to_left = False
to_up = False
to_down = False

to_right1 = False
to_left1 = False
to_up1 = False
to_down1 = False

clock = pygame.time.Clock()

while True:
    for event in pygame.event.get():
        
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                to_left = True
            if event.key == pygame.K_RIGHT:
                to_right= True
            if event.key == pygame.K_UP:
                to_up = True
            if event.key == pygame.K_DOWN:
                to_down = True 
            
            if event.key == pygame.K_a:
                to_left1 = True
            if event.key == pygame.K_d:
                to_right1 = True
            if event.key == pygame.K_w:
                to_up1 = True
            if event.key == pygame.K_s:
                to_down1 = True
            
        elif event.type == pygame.KEYUP:
            to_left = False
            to_right= False
            to_up = False
            to_down = False

            to_right1 = False
            to_left1 = False
            to_up1 = False
            to_down1 = False


        if event.type == pygame.QUIT:
            exit()

    if to_right and x < 640 - robot.get_width() :
        x += 2
    if to_left and x > 0:
        x -= 2
    if to_up and y > 0:
        y -= 2
    if to_down and y < 480-robot.get_height():
        y += 2

    
    if to_right1 and x1 < 640 - robot.get_width() :
        x1 += 2
    if to_left1 and x1 > 0:
        x1 -= 2
    if to_up1 and y1 > 0:
        y1 -= 2
    if to_down1 and y1 < 480-robot.get_height():
        y1 += 2

    window.fill((0, 0, 0))
    window.blit(robot, (x, y))
    window.blit(robot, (x1, y1))
    pygame.display.flip()

    clock.tick(60)
