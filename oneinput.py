import pygame
import sys

pygame.init()
pygame.font.init()

font = font = pygame.font.SysFont("monospace", 50)

clock = pygame.time.Clock

HEIGHT = 640
WIDTH = 640

score = 0

screen = pygame.display.set_mode((640,640))

running = True
while running:
    screen.fill((255,255,255))

    keys = pygame.key.get_pressed()
    if keys[pygame.K_SPACE]:
        score += 1

    score = str(score)

    score_text = font.render(score, True, (0,0,0))

    screen.blit(score, (320, 320))

    pygame.display.flip()
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            sys.exit
            running = False