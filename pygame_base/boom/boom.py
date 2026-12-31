# 아래의 폭발 프레임이 보이려면 boom-png-frames 폴더를 그대로 다운받아서 파이썬 폴더에 넣고 실행해야 함.

import sys
import pygame
from pygame.locals import *

pygame.init() # 파이게임 시동
FPSCLOCK = pygame.Clock()

boom_image = pygame.image.load("boom-png-frames/frame_000.png")
frame = 0

SURFACE = pygame.display.set_mode((640, 480))

state = 0

while True:
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()
        elif event.type == pygame.MOUSEBUTTONDOWN: # 마우스 클릭
            if pygame.mouse.get_pressed()[0]: # 왼쪽 마우스
                print("LEFT", state)
                if state == 0: # 보통 상태였다면
                    state = 1 # 폭발 상태로 변경
                    print("변경")

    if state == 1: # 폭발상태라면
        if frame < 96: # 마지막 모습일 때까지
            frame += 1 # 다음 모양으로
        else:
            state = 0 # 마지막까지 도달했다면 보통 상태로 변경
            frame = 0 # 처음 모양으로 변경
        boom_image = pygame.image.load(f"boom-png-frames/frame_{frame:03d}.png") # 000 ~ 096까지 계속 파일명 변경 적용

    SURFACE.fill((0, 0, 0))
   
    SURFACE.blit(boom_image, (50, 50)) # 이미지와, 좌표 지정
    pygame.display.update()
    FPSCLOCK.tick(60) # 1초에 60장 프레임
