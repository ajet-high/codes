# arrow.png, arrow_center.png 를 다운로드 받아서 python 폴더에 넣어두어야 한다.

import sys
import pygame
import math
from pygame.locals import *

class Arrow:
    def __init__(self, direct, x, y):
        self.x = x
        self.y = y
        self.direct = direct
        self.speed = 10

    def move(self):
        self.x += math.cos(math.radians(self.direct)) * self.speed
        self.y -= math.sin(math.radians(self.direct)) * self.speed
        
    def draw(self):
        shooted_arrow = pygame.transform.rotate(arrow_image, self.direct - 90)
        SURFACE.blit(shooted_arrow, (self.x - shooted_arrow.get_width() // 2, self.y - shooted_arrow.get_height() // 2))

pygame.init()

SURFACE = pygame.display.set_mode((1200, 900))

arrow_center_image = pygame.image.load("arrow_center.png")
arrow_image = pygame.image.load("arrow.png")
arrows = []

FPSCLOCK = pygame.time.Clock()

def get_degree(height, base):
    return (math.degrees(math.atan2(height, base))) * -1
 
while True:

    mouse_x, mouse_y = pygame.mouse.get_pos()
    #print(mouse_x, mouse_y)
    theta = get_degree(mouse_y - 800, mouse_x - 600)
    #print(get_degree(mouse_y - 800, mouse_x - 600))
    
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if pygame.mouse.get_pressed()[0]:
                print("LEFT")
                arrows.append(Arrow(theta, 600, 800))
                print(len(arrows))
                print(arrows[-1].direct)
            elif pygame.mouse.get_pressed()[2]:
                print("RIGHT")


    SURFACE.fill((0, 0, 0))
    rotated_arrow = pygame.transform.rotate(arrow_center_image, theta - 90)

    i = 0
    while i < len(arrows):
        if not (0 <= arrows[i].x <= 1200 and 0 <= arrows[i].y <= 900):
            del arrows[i]
            continue
        arrows[i].move()
        arrows[i].draw()
        i += 1
        

    SURFACE.blit(rotated_arrow, (600 - rotated_arrow.get_width() // 2, 800 - rotated_arrow.get_height() // 2))

    pygame.display.update()
    FPSCLOCK.tick(60)

# 화살표의 중심과 마우스의 중심이 이루는 각도의 tan 값은
# 높이 / 밑변이다.
# 즉, tan ( theat) = 높이 / 밑변
# 이때 높이는 y 좌표의 차이, 밑변은 x 좌표의 차이이므로
# mouse_y - 800, mouse_x - 600 으로 theta 를 구할 수 있다.
