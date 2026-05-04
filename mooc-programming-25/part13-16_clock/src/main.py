# WRITE YOUR SOLUTION HERE:

import pygame
import time, math

pygame.init()
display = pygame.display.set_mode((640, 480))
CX = 320
CY = 240

def clock_points(t: time):
    t = t
    h = t.tm_hour % 12
    m = t.tm_min
    s = t.tm_sec
    pygame.display.set_caption(time.strftime("%H:%M:%S", t))
    
    # Radii for hands
    Rh, Rm, Rs = 90, 140, 160

    # Angles (clockwise, 12 o'clock at top)
    ang_s = (s / 60) * 2*math.pi - math.pi/2
    ang_m = ((m + s/60) / 60) * 2*math.pi - math.pi/2
    ang_h = ((h + m/60) / 12) * 2*math.pi - math.pi/2

    second = (CX + Rs*math.cos(ang_s), CY + Rs*math.sin(ang_s))
    minute = (CX + Rm*math.cos(ang_m), CY + Rm*math.sin(ang_m))
    hour   = (CX + Rh*math.cos(ang_h), CY + Rh*math.sin(ang_h))
    return hour, minute, second


while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit()
    
    t = time.localtime()
    pygame.display.set_caption(time.strftime("%H:%M:%S", t))

    hour, minute, second = clock_points(t)
    
    display.fill((0, 0, 0))
    pygame.draw.circle(display, (255, 0, 0), (CX, CY), 200)
    pygame.draw.circle(display, (0, 0, 0), (CX, CY), 190)
    pygame.draw.circle(display, (255, 0, 0), (CX, CY), 10)
    pygame.draw.line(display, (0, 0, 255), (minute[0], minute[1]), (CX, CY), 2) #minute
    pygame.draw.line(display, (0, 0, 255), (second[0], second[1]), (CX, CY), 1) #second
    pygame.draw.line(display, (0, 0, 255), (hour[0], hour[1]), (CX, CY), 3) #hour
    pygame.display.flip()
    time.sleep(1)
