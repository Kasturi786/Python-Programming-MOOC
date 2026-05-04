# WRITE YOUR SOLUTION HERE:
import pygame
import math

pygame.init()
window = pygame.display.set_mode((640, 480))

robot = pygame.image.load("src/robot.png")

radius = 130
'''
angle0 = 0
angle1 = 0.2*math.pi
angle2 = 0.4*math.pi
angle3 = 0.6*math.pi
angle4 = 0.8*math.pi
angle5 = 1.0*math.pi
angle6 = 1.2*math.pi
angle7 = 1.4*math.pi
angle8 = 1.6*math.pi
angle9 = 1.8*math.pi
'''
angles = [0,0.2*math.pi,0.4*math.pi,0.6*math.pi,0.8*math.pi,1.0*math.pi,1.2*math.pi,1.4*math.pi,1.6*math.pi,1.8*math.pi]
clock = pygame.time.Clock()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit()
    '''
    x = 320+math.cos(angle0)*radius-robot.get_width()/2
    y = 240+math.sin(angle0)*radius-robot.get_height()/2
    x1 = 320+math.cos(angle1)*radius-robot.get_width()/2
    y1 = 240+math.sin(angle1)*radius-robot.get_height()/2
    x2 = 320+math.cos(angle2)*radius-robot.get_width()/2
    y2 = 240+math.sin(angle2)*radius-robot.get_height()/2
    x3 = 320+math.cos(angle3)*radius-robot.get_width()/2
    y3 = 240+math.sin(angle3)*radius-robot.get_height()/2
    x4 = 320+math.cos(angle4)*radius-robot.get_width()/2
    y4 = 240+math.sin(angle4)*radius-robot.get_height()/2
    x5 = 320+math.cos(angle5)*radius-robot.get_width()/2
    y5 = 240+math.sin(angle5)*radius-robot.get_height()/2
    x6 = 320+math.cos(angle6)*radius-robot.get_width()/2
    y6 = 240+math.sin(angle6)*radius-robot.get_height()/2
    x7 = 320+math.cos(angle7)*radius-robot.get_width()/2
    y7 = 240+math.sin(angle7)*radius-robot.get_height()/2
    x8 = 320+math.cos(angle8)*radius-robot.get_width()/2
    y8 = 240+math.sin(angle8)*radius-robot.get_height()/2
    x9 = 320+math.cos(angle9)*radius-robot.get_width()/2
    y9 = 240+math.sin(angle9)*radius-robot.get_height()/2
    '''

    window.fill((0, 0, 0))
    for angle in angles:
        x = 320+math.cos(angle)*radius-robot.get_width()/2
        y = 240+math.sin(angle)*radius-robot.get_height()/2
        window.blit(robot, (x, y))
    '''
    window.blit(robot, (x, y))
    window.blit(robot, (x1, y1))
    window.blit(robot, (x2, y2))
    window.blit(robot, (x3, y3))
    window.blit(robot, (x4, y4))
    window.blit(robot, (x5, y5))
    window.blit(robot, (x6, y6))
    window.blit(robot, (x7, y7))
    window.blit(robot, (x8, y8))
    window.blit(robot, (x9, y9))
    '''
    pygame.display.flip()
    
    angles = [angle+0.01 for angle in angles]
    '''
    angle0 += 0.01
    angle1 += 0.01
    angle2 += 0.01
    angle3 += 0.01
    angle4 += 0.01
    angle5 += 0.01
    angle6 += 0.01
    angle7 += 0.01
    angle8 += 0.01
    angle9 += 0.01
    '''

    clock.tick(60)