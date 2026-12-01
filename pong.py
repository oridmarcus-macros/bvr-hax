import pygame

pygame.init

screen = pygame.display.set_mode((640,640))

running = True
while running:
    screen.fill((255,255,255))

    pong1ypos = pygame.mouse.get_pos()[1]

    pygame.draw.circle(screen,(0,0,0), (320,320), 5)

    pygame.display.flip()

    for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False


pygame.quit()